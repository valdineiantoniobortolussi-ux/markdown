# Documentação: pre_process

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\pre_process.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `_replace_equations`

```python
def _replace_equations(tag: Tag):
```

Replaces OMML (Office Math Markup Language) elements with their LaTeX equivalents.

Args:
tag (Tag): A BeautifulSoup Tag object representing the OMML element. Could be either "oMathPara" or "oMath".

Raises:
ValueError: If the tag is not supported.

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\pre_process.py:74`

