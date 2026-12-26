"""Offline parsing and rules. Nothing here opens links or resolves domains."""
import csv, ipaddress, re, sys
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

MAX_BYTES = 2_000_000
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "ow.ly", "cutt.ly"}
URL_RE = re.compile(r"https?://[^\s<>\"']+", re.I)
FIELDS = ["id", "from", "reply_to", "return_path", "subject", "body"]

def make(mid, sender="", reply_to="", return_path="", subject="", body=""):
    links = []  # (visible text, real target)
    if re.search(r"<(a|html|body|p|div|br)\b", body, re.I):
        soup = BeautifulSoup(body, "html.parser")
        links = [(a.get_text(" ", strip=True), a["href"]) for a in soup.find_all("a", href=True)]
        body = soup.get_text(" ", strip=True)
    seen = {h for _, h in links}
    links += [("", u.rstrip(".,)")) for u in URL_RE.findall(body) if u.rstrip(".,)") not in seen]
    return dict(id=mid, sender=sender, reply_to=reply_to, return_path=return_path,
                subject=subject, body=body, links=links)

def _eml(path):
    m = BytesParser(policy=policy.default).parsebytes(path.read_bytes())
    parts = []
    for kind in ("html", "plain"):  # HTML first: it holds the real link targets
        part = m.get_body(preferencelist=(kind,))
        if part is not None:
            try:
                parts.append(part.get_content())
            except (LookupError, ValueError):
                parts.append(part.get_payload(decode=True).decode("utf-8", "replace"))
    h = lambda k: str(m.get(k, ""))
    return make(path.name, h("From"), h("Reply-To"), h("Return-Path"), h("Subject"),
                parts[0] if parts else "")

def load(path):
    if str(path) == "-":  # pasted or piped text
        data = sys.stdin.buffer.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("input is larger than 2 MB")
        return [make("stdin", body=data.decode("utf-8-sig", errors="replace"))]
    path = Path(path)
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("input is larger than 2 MB")
    if path.suffix.lower() == ".eml":
        return [_eml(path)]
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = csv.DictReader(f)
            if "body" not in (rows.fieldnames or []):
                raise ValueError("CSV needs a 'body' column")
            return [make(r.get("id") or str(i), *((r.get(k) or "") for k in FIELDS[1:]))
                    for i, r in enumerate(rows, 2)]
    return [make(path.name, body=path.read_text(encoding="utf-8", errors="replace"))]

def defang(url):
    return url.replace("http", "hxxp").replace(".", "[.]")

def _host(url):
    try:
        u = urlsplit(url if "://" in url else "http://" + url)
        return (u.hostname or "").lower(), "@" in u.netloc
    except ValueError:
        return "", False

def _is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False

def _domain(address):
    return parseaddr(address)[1].rpartition("@")[2].lower()

def check(msg):
    """Return (score 0-100, fired rules). Each rule counts once per message."""
    hits = {}
    def hit(rule, weight, evidence):
        hits.setdefault(rule, (weight, evidence))
    for text, href in msg["links"]:
        if href.lower().startswith(("mailto:", "tel:", "#")):
            continue
        host, at = _host(href)
        shown = defang(href[:120])
        if _is_ip(host): hit("IP_HOST", 40, shown)
        if "xn--" in host: hit("PUNYCODE", 30, shown)
        if not _is_ip(host) and host.count(".") >= 4: hit("MANY_SUBDOMAINS", 20, shown)
        if at: hit("AT_IN_URL", 40, shown)
        if host in SHORTENERS: hit("SHORTENER", 20, shown)
        m = re.search(r"(?:https?://|www\.)[^\s/]+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|net|org|jo|test)\b", text, re.I)
        if m and host and _host(m.group())[0].removeprefix("www.") != host.removeprefix("www."):
            hit("LINK_MISMATCH", 40, f"text {defang(m.group())} -> {shown}")
    a, b = _domain(msg["sender"]), _domain(msg["reply_to"])
    if a and b and a != b:
        hit("REPLY_TO_MISMATCH", 25, f"From @{defang(a)} / Reply-To @{defang(b)}")
    fired = [{"rule": k, "weight": w, "evidence": e} for k, (w, e) in hits.items()]
    return min(100, sum(f["weight"] for f in fired)), fired

def verdict(score):
    return "Phishing" if score >= 70 else "Suspicious" if score >= 35 else "Likely safe"
