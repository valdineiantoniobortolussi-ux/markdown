# Documentação: _exceptions

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `MarkItDownException`

```python
class MarkItDownException(Exception):
```

Base exception class for MarkItDown.

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py:11`


## `MissingDependencyException`

```python
class MissingDependencyException(MarkItDownException):
```

Converters shipped with MarkItDown may depend on optional
dependencies. This exception is thrown when a converter's
convert() method is called, but the required dependency is not
installed. This is not necessarily a fatal error, as the converter
will simply be skipped (an error will bubble up only if no other
suitable converter is found).

Error messages should clearly indicate which dependency is missing.

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py:19`


## `UnsupportedFormatException`

```python
class UnsupportedFormatException(MarkItDownException):
```

Thrown when no suitable converter was found for the given file.

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py:34`


## `FailedConversionAttempt`

```python
class FailedConversionAttempt(object):
```

Represents an a single attempt to convert a file.

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py:42`


### `__init__`

```python
def __init__(self, converter: Any, exc_info: Optional[tuple] = None):
```

📁 **Arquivo:** `:47`


## `FileConversionException`

```python
class FileConversionException(MarkItDownException):
```

Thrown when a suitable converter was found, but the conversion
process fails for any reason.

📁 **Arquivo:** `packages\markitdown\src\markitdown\_exceptions.py:52`

