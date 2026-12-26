# 04. Security
- Analysis makes no HTTP requests or DNS lookups (tests block both).
- HTML is converted to text with BeautifulSoup; nothing is rendered or loaded.
- Attachments are not opened.
- Input over 2 MB is rejected.
- Links in rule evidence are defanged. CSV cells that start like formulas are prefixed with a quote.
- Only load a model file that you trained yourself (joblib files can run code).
- Limit: the top words and message ids in reports come from the message itself.
