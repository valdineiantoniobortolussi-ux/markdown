# Documentação: omml

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py`
📅 **Gerado em:** 09/01/2026 22:03:28

---


## `Tag2Method`

```python
class Tag2Method(object):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:75`


### `call_method`

```python
def call_method(self, elm, stag=None):
```

📁 **Arquivo:** `:76`


### `process_children_list`

```python
def process_children_list(self, elm, include=None):
```

process children of the elm,return iterable

📁 **Arquivo:** `:86`


### `process_children_dict`

```python
def process_children_dict(self, elm, include=None):
```

process children of the elm,return dict

📁 **Arquivo:** `:103`


### `process_children`

```python
def process_children(self, elm, include=None):
```

process children of the elm,return string

📁 **Arquivo:** `:112`


### `process_unknow`

```python
def process_unknow(self, elm, stag):
```

📁 **Arquivo:** `:123`


## `Pr`

```python
class Pr(Tag2Method):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:127`


### `__init__`

```python
def __init__(self, elm):
```

📁 **Arquivo:** `:136`


### `__str__`

```python
def __str__(self):
```

📁 **Arquivo:** `:140`


### `__unicode__`

```python
def __unicode__(self):
```

📁 **Arquivo:** `:143`


### `__getattr__`

```python
def __getattr__(self, name):
```

📁 **Arquivo:** `:146`


### `do_brk`

```python
def do_brk(self, elm):
```

📁 **Arquivo:** `:149`


### `do_common`

```python
def do_common(self, elm):
```

📁 **Arquivo:** `:153`


## `oMath2Latex`

```python
class oMath2Latex(Tag2Method):
```

Convert oMath element of omml to latex

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:170`


### `__init__`

```python
def __init__(self, element):
```

📁 **Arquivo:** `:179`


### `__str__`

```python
def __str__(self):
```

📁 **Arquivo:** `:182`


### `__unicode__`

```python
def __unicode__(self):
```

📁 **Arquivo:** `:185`


### `process_unknow`

```python
def process_unknow(self, elm, stag):
```

📁 **Arquivo:** `:188`


### `latex`

```python
def latex(self):
```

📁 **Arquivo:** `:197`


### `do_acc`

```python
def do_acc(self, elm):
```

the accent function

📁 **Arquivo:** `:200`


### `do_bar`

```python
def do_bar(self, elm):
```

the bar function

📁 **Arquivo:** `:210`


### `do_d`

```python
def do_d(self, elm):
```

the delimiter object

📁 **Arquivo:** `:219`


### `do_spre`

```python
def do_spre(self, elm):
```

the Pre-Sub-Superscript object -- Not support yet

📁 **Arquivo:** `:234`


### `do_sub`

```python
def do_sub(self, elm):
```

📁 **Arquivo:** `:240`


### `do_sup`

```python
def do_sup(self, elm):
```

📁 **Arquivo:** `:244`


### `do_f`

```python
def do_f(self, elm):
```

the fraction object

📁 **Arquivo:** `:248`


### `do_func`

```python
def do_func(self, elm):
```

the Function-Apply object (Examples:sin cos)

📁 **Arquivo:** `:257`


### `do_fname`

```python
def do_fname(self, elm):
```

the func name

📁 **Arquivo:** `:265`


### `do_groupchr`

```python
def do_groupchr(self, elm):
```

the Group-Character object

📁 **Arquivo:** `:281`


### `do_rad`

```python
def do_rad(self, elm):
```

the radical object

📁 **Arquivo:** `:290`


### `do_eqarr`

```python
def do_eqarr(self, elm):
```

the Array object

📁 **Arquivo:** `:302`


### `do_limlow`

```python
def do_limlow(self, elm):
```

the Lower-Limit object

📁 **Arquivo:** `:312`


### `do_limupp`

```python
def do_limupp(self, elm):
```

the Upper-Limit object

📁 **Arquivo:** `:323`


### `do_lim`

```python
def do_lim(self, elm):
```

the lower limit of the limLow object and the upper limit of the limUpp function

📁 **Arquivo:** `:330`


### `do_m`

```python
def do_m(self, elm):
```

the Matrix object

📁 **Arquivo:** `:336`


### `do_mr`

```python
def do_mr(self, elm):
```

a single row of the matrix m

📁 **Arquivo:** `:348`


### `do_nary`

```python
def do_nary(self, elm):
```

the n-ary object

📁 **Arquivo:** `:356`


### `do_r`

```python
def do_r(self, elm):
```

Get text from 'r' element,And try convert them to latex symbols
@todo text style support , (sty)
@todo \text (latex pure text support)

📁 **Arquivo:** `:369`


## `load`

```python
def load(stream):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:43`


## `load_string`

```python
def load_string(string):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:49`


## `escape_latex`

```python
def escape_latex(strs):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:55`


## `get_val`

```python
def get_val(key, default=None, store=CHR):
```

📁 **Arquivo:** `packages\markitdown\src\markitdown\converter_utils\docx\math\omml.py:68`

