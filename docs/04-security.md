# 04. Security & Privacy Controls — PhishLens

## 1. Threat Model & Safety Guarantees
* **Strict Offline Execution:** PhishLens performs zero network calls (no HTTP requests, no DNS queries, no WHOIS lookups). Analysts can safely scan malicious emails without alerting attackers or triggering tracking pixels.
* **Static String Parsing Only:** HTML bodies are stripped using `BeautifulSoup` without rendering scripts, images, or remote CSS.
* **No Attachment Execution:** Attachments are inspected by filename/metadata only and are never written to disk or executed.

## 2. Input Validation & Hardening
* Malformed RFC-822 headers and invalid encodings are handled gracefully using Python's `errors="replace"` policy.
* File paths are validated before reading, returning clean CLI exit codes (`2` for usage/file errors) instead of unhandled stack traces.