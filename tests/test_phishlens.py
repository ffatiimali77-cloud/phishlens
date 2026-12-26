import os
import socket
import pytest
from phishlens.core import make, check, verdict, load

@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def fail(*a, **k): raise AssertionError("network used")
    monkeypatch.setattr(socket.socket, "connect", fail)
    monkeypatch.setattr(socket, "getaddrinfo", fail)

def rules(body="", **kw):
    return {f["rule"] for f in check(make("t", body=body, **kw))[1]}

@pytest.mark.parametrize("url,rule", [
    ("http://192.0.2.1/a", "IP_HOST"), ("http://xn--pple-43d.test", "PUNYCODE"),
    ("http://a.b.c.d.example.test", "MANY_SUBDOMAINS"), ("http://x@evil.test", "AT_IN_URL"),
    ("http://bit.ly/a", "SHORTENER")])
def test_url_rules(url, rule):
    assert rule in rules(url)

def test_benign():
    assert rules('<a href="https://www.example.com/x">example.com</a>') == set()

def test_headers():
    assert "REPLY_TO_MISMATCH" in rules(sender="a@example.com", reply_to="b@evil.test")

def test_sample_eml():
    score, fired = check(load("data/sample.eml")[0])
    assert verdict(score) == "Phishing"
    assert "LINK_MISMATCH" in {f["rule"] for f in fired}

def test_bad_url_and_batch(tmp_path):
    p = tmp_path / "b.csv"
    p.write_text("id,body\n1,http://[bad\n2,hello\n")
    assert [m["id"] for m in load(p)] == ["1", "2"]
    for m in load(p): check(m)

def test_full_analyze_offline(tmp_path, monkeypatch):
    import io, sys
    from phishlens import ml
    from phishlens.__main__ import analyze
    data = os.path.abspath("data")
    monkeypatch.setattr(ml, "MODEL", tmp_path / "model.joblib")
    ml.train(data)
    batch = tmp_path / "b.csv"
    batch.write_text("id,body\n1,hello\n")
    text = tmp_path / "t.txt"
    text.write_text("Verify now http://192.0.2.7")
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(text.read_bytes())))
    for source in ["data/sample.eml", str(batch), str(text), "-"]:
        analyze(source, tmp_path / "out")
        assert (tmp_path / "out" / "results.json").exists()
