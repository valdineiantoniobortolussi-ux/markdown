# Documentação: _pptx_converter

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_pptx_converter.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `PptxConverter`

```python
class PptxConverter(DocumentConverter):
```

Converts PPTX files to Markdown. Supports heading, tables and images with alt text.

📁 **Arquivo:** `packages\markitdown\src\markitdown\converters\_pptx_converter.py:34`


### `__init__`

```python
def __init__(self):
```

📁 **Arquivo:** `:39`


### `_is_picture`

```python
def _is_picture(self, shape):
```

📁 **Arquivo:** `:202`


### `_is_table`

```python
def _is_table(self, shape):
```

📁 **Arquivo:** `:210`


### `_convert_table_to_markdown`

```python
def _convert_table_to_markdown(self, table, **kwargs):
```

📁 **Arquivo:** `:215`


### `_convert_chart_to_markdown`

```python
def _convert_chart_to_markdown(self, chart):
```

📁 **Arquivo:** `:235`

