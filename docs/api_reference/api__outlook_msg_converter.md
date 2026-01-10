# Documentação: _outlook_msg_converter

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_outlook_msg_converter.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `OutlookMsgConverter`

```python
class OutlookMsgConverter(DocumentConverter):
```

Converts Outlook .msg files to markdown by extracting email metadata and content.

Uses the olefile package to parse the .msg file structure and extract:
- Email headers (From, To, Subject)
- Email body content

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_outlook_msg_converter.py:24`

