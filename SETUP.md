# Configuração do Ambiente de Desenvolvimento

## 📋 Sumário
- [Introdução](#introdução)
- [Requisitos do Sistema](#requisitos-do-sistema)
- [Etapas de Configuração](#etapas-de-configuração)
- [Validação da Instalação](#validação-da-instalação)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Próximos Passos](#próximos-passos)

---

## Introdução

Este documento descreve o processo completo de configuração do ambiente de desenvolvimento para o projeto **MarkItDown** com suas extensões MCP (Model Context Protocol) e a integração com um ERP documentado em Markdown para fins de pesquisa acadêmica de doutorado.

**Data de Configuração:** 9 de janeiro de 2026  
**Versão Python:** 3.12.11  
**Gerenciador de Pacotes:** uv (0.9.24)

---

## Requisitos do Sistema

### Hardware Mínimo
- Processador: Intel/AMD x64 moderno
- RAM: 4GB (recomendado 8GB+)
- Espaço em disco: 2GB livres

### Software Obrigatório
- **Sistema Operacional:** Windows 10+ (testado em Windows)
- **Python:** 3.12+ (compatível com 3.10, 3.11, 3.13)
- **Git:** para controle de versão
- **uv:** gerenciador de pacotes Python moderno

### Ferramentas Instaladas
```
uv              : 0.9.24  (Python package manager)
Python          : 3.12.11 (CPython)
pip             : integrado com uv
```

---

## Etapas de Configuração

### 1. Limpeza de Ambientes Anteriores

Remove qualquer ambiente virtual ou venv existente:

```powershell
Remove-Item -Path ".venv" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item -Path "venv" -Recurse -Force -ErrorAction SilentlyContinue
```

**Status:** ✅ Concluído

---

### 2. Instalação do uv (Gestor de Pacotes)

O `uv` é um gerenciador de pacotes Python moderno, escrito em Rust, que oferece:
- Resolução de dependências mais rápida
- Melhor controle de versões
- Melhor integração com ambientes virtuais
- Performance superior ao pip tradicional

#### Verificar Instalação

```powershell
uv --version
```

**Saída esperada:**
```
uv 0.9.24 (0fda1525e 2026-01-09)
```

**Status:** ✅ Concluído

---

### 3. Criação do Ambiente Virtual com uv

Cria um novo ambiente virtual isolado com Python 3.12:

```powershell
uv venv --python 3.12 .venv
```

**Saída:**
```
Using CPython 3.12.11
Creating virtual environment at: .venv
Activate with: .venv\Scripts\activate
```

**Localização:** `c:\fenix\markitdown\.venv`  
**Status:** ✅ Concluído

---

### 4. Ativação do Ambiente Virtual

No PowerShell do Windows:

```powershell
. .venv\Scripts\Activate.ps1
```

**Indicador de Ativação:**
```
(.venv) PS C:\fenix\markitdown>
```

O prefixo `(.venv)` indica que o ambiente está ativo.

**Status:** ✅ Concluído

---

### 5. Instalação de Dependências do markitdown-mcp

Instala o pacote principal e todas as suas dependências em modo desenvolvimento:

```powershell
uv pip install -e ./packages/markitdown-mcp
```

#### Dependências Instaladas (74 pacotes)

**Core Dependencies:**
- `mcp~=1.8.0` - Model Context Protocol server framework
- `markitdown[all]>=0.1.1,<0.2.0` - Conversor universal de arquivos para Markdown
- `starlette>=0.36.0` - Framework web ASGI moderno
- `uvicorn[standard]>=0.24.0` - Servidor ASGI de produção

**Dependências de MarkItDown (Conversores):**
- `beautifulsoup4` - Parsing HTML
- `requests` - HTTP client
- `markdownify` - HTML → Markdown
- `magika~=0.6.1` - Detecção de tipo de arquivo
- `charset-normalizer` - Normalização de encoding
- `defusedxml` - Parsing XML seguro
- `onnxruntime<=1.20.1` - Machine learning inference
- `lxml` - Parsing XML/HTML avançado
- `pdfminer.six>=20251230` - Extração de PDF
- `pdfplumber>=0.11.9` - Análise de PDF
- `python-pptx` - Processamento PowerPoint
- `mammoth~=1.11.0` - Conversão DOCX
- `pandas` - Análise de dados / Excel
- `openpyxl` - Processamento XLSX
- `xlrd` - Leitura de XLS
- `pydub` - Processamento de áudio
- `SpeechRecognition` - Transcrição de áudio
- `youtube-transcript-api~=1.0.0` - Transcrição YouTube
- `azure-ai-documentintelligence` - OCR via Azure
- `azure-identity` - Autenticação Azure

**Dependências do MCP:**
- `anyio>=4.5` - Async I/O library
- `httpx-sse>=0.4` - HTTP Server-Sent Events
- `httpx>=0.27` - HTTP client
- `pydantic-settings>=2.5.2` - Config management
- `pydantic<3.0.0,>=2.7.2` - Data validation
- `python-multipart>=0.0.9` - Multipart form parsing
- `sse-starlette>=1.6.1` - SSE support para Starlette

**Dependências Adicionais:**
- `click>=7.0` - CLI framework
- `h11>=0.8` - HTTP/1.1 parser
- `colorama>=0.4` - Cores no terminal
- `httptools>=0.6.3` - Parser HTTP otimizado
- `python-dotenv>=0.13` - Carregamento de .env
- `pyyaml>=5.1` - Parsing YAML
- `watchfiles>=0.13` - Monitoramento de arquivos
- `websockets>=10.4` - WebSocket support

**Tempo de Instalação:** ~1 minuto 11 segundos  
**Tamanho Total:** ~300MB (incluindo binários compilados)  
**Status:** ✅ Concluído

---

### 6. Validação das Importações

Testa se todas as importações críticas funcionam:

```powershell
python -c "from mcp.server.fastmcp import FastMCP; from markitdown import MarkItDown; from starlette.applications import Starlette; import uvicorn; print('✅ Todas as importações funcionam!')"
```

**Resultado:**
```
✅ Todas as importações funcionam corretamente!
FastMCP: OK
MarkItDown: OK
Starlette: OK
uvicorn: OK
```

**Status:** ✅ Concluído

---

## Validação da Instalação

### Teste Completo

Para validar completamente a instalação, teste cada módulo:

```python
# Test FastMCP
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("test-server")
print("FastMCP loaded successfully")

# Test MarkItDown
from markitdown import MarkItDown
md = MarkItDown()
print("MarkItDown loaded successfully")

# Test Starlette
from starlette.applications import Starlette
from starlette.routing import Route
print("Starlette loaded successfully")

# Test uvicorn
import uvicorn
print(f"uvicorn version: {uvicorn.__version__}")
```

### Executar Script

```powershell
python -c "
from mcp.server.fastmcp import FastMCP
from markitdown import MarkItDown
from starlette.applications import Starlette
import uvicorn

print('✅ Instalação validada com sucesso!')
print('Pronto para usar o servidor MCP MarkItDown')
"
```

---

## Estrutura do Projeto

```
c:\fenix\markitdown\
├── .venv/                          # Ambiente virtual (criado com uv)
│   ├── Scripts/
│   │   ├── activate                # Script de ativação (bash)
│   │   ├── Activate.ps1            # Script de ativação (PowerShell)
│   │   └── python.exe              # Executável Python
│   ├── Lib/
│   │   └── site-packages/          # Pacotes instalados
│   └── pyvenv.cfg                  # Configuração do venv
│
├── packages/
│   ├── markitdown/                 # Pacote principal
│   │   ├── src/
│   │   │   └── markitdown/
│   │   │       ├── __main__.py
│   │   │       ├── _markitdown.py
│   │   │       ├── converters/     # Conversores por tipo
│   │   │       └── converter_utils/
│   │   ├── tests/
│   │   └── pyproject.toml
│   │
│   ├── markitdown-mcp/             # Servidor MCP para MarkItDown
│   │   ├── src/
│   │   │   └── markitdown_mcp/
│   │   │       └── __main__.py      # Ponto de entrada
│   │   ├── tests/
│   │   ├── pyproject.toml           # Dependências atualizadas
│   │   └── Dockerfile
│   │
│   └── markitdown-sample-plugin/   # Exemplo de plugin
│
├── SETUP.md                        # Este arquivo (documentação de setup)
├── README.md                       # README principal
├── SECURITY.md                     # Política de segurança
├── LICENSE                         # Licença MIT
└── pyproject.toml                  # Config do workspace
```

---

## Próximos Passos

### 1. Testar o Servidor MCP

Inicie o servidor em modo SSE:

```powershell
python -m markitdown_mcp.__main__ --http --host 127.0.0.1 --port 3001
```

**Saída esperada:**
```
INFO:     Uvicorn running on http://127.0.0.1:3001
INFO:     Application startup complete
Application started with StreamableHTTP session manager!
```

### 2. Testar Conversão de Arquivo

```powershell
python -c "
from markitdown import MarkItDown

# Converter arquivo local
md = MarkItDown()
result = md.convert('test.pdf')
print(result.markdown)
"
```

### 3. Estruturar Documentação do ERP

Criar templates de documentação em Markdown para:
- Arquitetura do sistema
- Módulos e APIs
- Especificações funcionais
- Testes e validação
- Capítulos da tese de doutorado

### 4. Integrar CI/CD

Configurar automação para:
- Gerar documentação automaticamente
- Validar importações
- Testar conversões
- Publicar documentação

---

## Troubleshooting

### Problema: "uv not found"

**Solução:** Reinstale com binário correto
```powershell
pip install --force-reinstall --no-cache-dir uv
```

### Problema: ".venv\Scripts\Activate.ps1 not found"

**Solução:** Recriar ambiente
```powershell
Remove-Item .venv -Recurse -Force
uv venv --python 3.12 .venv
```

### Problema: "ModuleNotFoundError: No module named 'mcp'"

**Solução:** Verificar se ambiente está ativado
```powershell
# Verificar prompt - deve começar com (.venv)
# Se não estiver, ativar:
. .venv\Scripts\Activate.ps1
```

### Problema: Versão Python errada

**Solução:** Especificar versão ao criar venv
```powershell
uv venv --python 3.12.11 .venv
```

---

## Comandos Úteis

### Gerenciamento do Ambiente

```powershell
# Ativar ambiente
. .venv\Scripts\Activate.ps1

# Desativar ambiente
deactivate

# Listar pacotes instalados
uv pip list

# Instalar novo pacote
uv pip install <package_name>

# Atualizar pacote
uv pip install --upgrade <package_name>

# Remover pacote
uv pip uninstall <package_name>

# Congelar dependências
uv pip freeze > requirements.txt
```

### Desenvolvimento

```powershell
# Executar em modo desenvolvimento
python -m markitdown_mcp.__main__ --http

# Executar testes
python -m pytest tests/

# Verificar tipos com mypy
mypy --install-types --non-interactive src/markitdown_mcp tests
```

---

## Documentação Oficial

- **MarkItDown:** https://github.com/microsoft/markitdown
- **uv Documentation:** https://docs.astral.sh/uv/
- **MCP Specification:** https://modelcontextprotocol.io/
- **Starlette:** https://www.starlette.io/
- **Uvicorn:** https://www.uvicorn.org/

---

## Licença

MIT License - Veja [LICENSE](LICENSE) para detalhes

---

**Última Atualização:** 9 de janeiro de 2026  
**Mantido por:** Desenvolvimento de ERP com Documentação em Markdown
