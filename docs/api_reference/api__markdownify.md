# Documentação: _markdownify

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_markdownify.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `_CustomMarkdownify`

```python
class _CustomMarkdownify(markdownify.MarkdownConverter):
```

A custom version of markdownify's MarkdownConverter. Changes include:

- Altering the default heading style to use '#', '##', etc.
- Removing javascript hyperlinks.
- Truncating images with large data:uri sources.
- Ensuring URIs are properly escaped, and do not conflict with Markdown syntax

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_markdownify.py:8`


### `__init__`

```python
def __init__(self, **options: Any):
```

📁 **Arquivo:** `:18`

