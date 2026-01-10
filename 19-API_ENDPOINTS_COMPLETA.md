# 📡 API ENDPOINTS COMPLETA — Referência de Rotas

**Data:** 10 de janeiro de 2026  
**Versão:** 1.0  
**Status:** ✅ Referência Completa

---

## 📍 Base URLs

| Ambiente | Flask | FastAPI |
|----------|-------|---------|
| **Desenvolvimento** | `http://localhost:5000/api/v1` | `http://localhost:8000/api/v1` |
| **Produção** | `https://api.seuedominio.com/api/v1` | `https://api.seuedominio.com/api/v1` |

---

## 🏢 GRUPO: CLIENTES

### 1. Criar Cliente
```
POST /clientes
```

**Request Body:**
```json
{
  "nome": "Acme Corporation",
  "tipo_pessoa": "JURIDICA",
  "cnpj": "12.345.678/0001-90",
  "telefone": "+55 11 98765-4321",
  "email": "contato@acme.com",
  "endereco": "Rua Principal, 123",
  "bairro": "Centro",
  "cidade": "São Paulo",
  "estado": "SP",
  "cep": "01310-100",
  "limite_credito": 50000.00
}
```

**Response (201):**
```json
{
  "id": 1,
  "nome": "Acme Corporation",
  "tipo_pessoa": "JURIDICA",
  "cnpj": "12.345.678/0001-90",
  "telefone": "+55 11 98765-4321",
  "email": "contato@acme.com",
  "endereco": "Rua Principal, 123",
  "bairro": "Centro",
  "cidade": "São Paulo",
  "estado": "SP",
  "cep": "01310-100",
  "limite_credito": 50000.00,
  "saldo": 0.00,
  "ativo": true,
  "data_cadastro": "2024-01-10T14:30:00",
  "data_atualizacao": "2024-01-10T14:30:00"
}
```

**Códigos de Erro:**
| Código | Descrição |
|--------|-----------|
| 400 | Dados inválidos (CNPJ/CPF duplicado, email inválido) |
| 422 | Validação Pydantic falhou |

---

### 2. Listar Clientes
```
GET /clientes?skip=0&limit=10
```

**Parâmetros Query:**
| Nome | Tipo | Default | Descrição |
|------|------|---------|-----------|
| `skip` | int | 0 | Quantidade de registros a pular |
| `limit` | int | 10 | Máximo de registros retornados |
| `ativo` | bool | null | Filtrar por ativo/inativo |
| `tipo_pessoa` | string | null | Filtrar por FISICA ou JURIDICA |

**Response (200):**
```json
{
  "total": 42,
  "skip": 0,
  "limit": 10,
  "clientes": [
    {
      "id": 1,
      "nome": "Acme Corporation",
      "tipo_pessoa": "JURIDICA",
      "email": "contato@acme.com",
      "telefone": "+55 11 98765-4321",
      "ativo": true,
      "limite_credito": 50000.00,
      "saldo": 12500.00,
      "data_cadastro": "2024-01-10T14:30:00"
    }
  ]
}
```

---

### 3. Obter Cliente Específico
```
GET /clientes/{id}
```

**Parâmetros URL:**
| Nome | Tipo | Descrição |
|------|------|-----------|
| `id` | int | ID do cliente |

**Response (200):**
```json
{
  "id": 1,
  "nome": "Acme Corporation",
  "tipo_pessoa": "JURIDICA",
  "cnpj": "12.345.678/0001-90",
  "telefone": "+55 11 98765-4321",
  "email": "contato@acme.com",
  "endereco": "Rua Principal, 123",
  "bairro": "Centro",
  "cidade": "São Paulo",
  "estado": "SP",
  "cep": "01310-100",
  "limite_credito": 50000.00,
  "saldo": 12500.00,
  "ativo": true,
  "data_cadastro": "2024-01-10T14:30:00",
  "data_atualizacao": "2024-01-10T14:30:00"
}
```

**Códigos de Erro:**
| Código | Descrição |
|--------|-----------|
| 404 | Cliente não encontrado |

---

### 4. Atualizar Cliente
```
PUT /clientes/{id}
```

**Request Body (todos campos opcionais):**
```json
{
  "nome": "Acme Corporation LTDA",
  "telefone": "+55 11 98765-4321",
  "email": "novoemail@acme.com",
  "limite_credito": 75000.00,
  "ativo": true
}
```

**Response (200):** Mesmo formato do GET /clientes/{id}

**Códigos de Erro:**
| Código | Descrição |
|--------|-----------|
| 404 | Cliente não encontrado |
| 400 | Dados inválidos |

---

### 5. Deletar Cliente
```
DELETE /clientes/{id}
```

**Response:** 204 No Content

**Códigos de Erro:**
| Código | Descrição |
|--------|-----------|
| 404 | Cliente não encontrado |

---

### 6. Obter Saldo do Cliente
```
GET /clientes/{id}/saldo
```

**Response (200):**
```json
{
  "id": 1,
  "nome": "Acme Corporation",
  "limite_credito": 50000.00,
  "saldo": 12500.00,
  "credito_disponivel": 37500.00,
  "percentual_utilizado": 25.0,
  "status_credito": "OK"
}
```

---

## 📦 GRUPO: PRODUTOS (Exemplo)

### 1. Criar Produto
```
POST /produtos
```

**Request Body:**
```json
{
  "codigo": "PROD001",
  "nome": "Notebook Gamer",
  "descricao": "Notebook com processador i9",
  "preco_custo": 2000.00,
  "preco_venda": 3500.00,
  "estoque_minimo": 5,
  "estoque_atual": 12,
  "sku": "NB-GAMER-001",
  "ativo": true
}
```

**Response (201):**
```json
{
  "id": 1,
  "codigo": "PROD001",
  "nome": "Notebook Gamer",
  "preco_custo": 2000.00,
  "preco_venda": 3500.00,
  "estoque_minimo": 5,
  "estoque_atual": 12,
  "margem_lucro": 75.0,
  "ativo": true,
  "data_cadastro": "2024-01-10T14:30:00"
}
```

---

### 2. Listar Produtos
```
GET /produtos?skip=0&limit=10
```

**Response (200):**
```json
{
  "total": 156,
  "skip": 0,
  "limit": 10,
  "produtos": [...]
}
```

---

### 3. Obter Produto
```
GET /produtos/{id}
```

**Response (200):** Mesmo formato do POST

---

### 4. Atualizar Produto
```
PUT /produtos/{id}
```

**Request Body:** Campos opcionais

---

### 5. Deletar Produto
```
DELETE /produtos/{id}
```

**Response:** 204 No Content

---

### 6. Obter Estoque
```
GET /produtos/{id}/estoque
```

**Response (200):**
```json
{
  "id": 1,
  "codigo": "PROD001",
  "nome": "Notebook Gamer",
  "estoque_atual": 12,
  "estoque_minimo": 5,
  "precisa_reposicao": false,
  "diferenca": 0
}
```

---

## 📋 CÓDIGOS DE STATUS HTTP

| Código | Significado | Quando Usar |
|--------|-----------|------------|
| **200** | OK | Sucesso em GET, PUT |
| **201** | Created | Sucesso em POST |
| **204** | No Content | Sucesso em DELETE |
| **400** | Bad Request | Dados inválidos |
| **401** | Unauthorized | Sem autenticação |
| **403** | Forbidden | Sem permissão |
| **404** | Not Found | Recurso não existe |
| **422** | Validation Error | Validação Pydantic falhou |
| **500** | Server Error | Erro interno |

---

## 🔐 AUTENTICAÇÃO (Futuro)

```
Authorization: Bearer <token_jwt>
```

---

## ⚡ RATE LIMITING (Futuro)

```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1704902400
```

---

## 📊 EXEMPLOS cURL

### Criar Cliente
```bash
curl -X POST http://localhost:5000/api/v1/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Acme Corp",
    "tipo_pessoa": "JURIDICA",
    "cnpj": "12.345.678/0001-90",
    "email": "contato@acme.com",
    "telefone": "+55 11 98765-4321"
  }'
```

### Listar Clientes
```bash
curl http://localhost:5000/api/v1/clientes?skip=0&limit=5
```

### Obter Cliente
```bash
curl http://localhost:5000/api/v1/clientes/1
```

### Atualizar Cliente
```bash
curl -X PUT http://localhost:5000/api/v1/clientes/1 \
  -H "Content-Type: application/json" \
  -d '{
    "limite_credito": 75000.00
  }'
```

### Deletar Cliente
```bash
curl -X DELETE http://localhost:5000/api/v1/clientes/1
```

---

## 🐍 EXEMPLOS Python (requests)

### Criar Cliente
```python
import requests

url = "http://localhost:5000/api/v1/clientes"
payload = {
    "nome": "Acme Corp",
    "tipo_pessoa": "JURIDICA",
    "cnpj": "12.345.678/0001-90",
    "email": "contato@acme.com",
    "telefone": "+55 11 98765-4321"
}

response = requests.post(url, json=payload)
print(response.json())  # Retorna cliente criado com ID
```

### Listar Clientes
```python
response = requests.get(
    "http://localhost:5000/api/v1/clientes",
    params={"skip": 0, "limit": 10}
)
print(response.json())
```

### Obter Cliente
```python
response = requests.get("http://localhost:5000/api/v1/clientes/1")
print(response.json())
```

---

## 🔄 PADRÃO DE RESPOSTA DE ERRO

### Erro 400
```json
{
  "erro": "CNPJ já existe no sistema"
}
```

### Erro 404
```json
{
  "erro": "Cliente não encontrado"
}
```

### Erro 422 (Validação)
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

---

## 📚 DOCUMENTAÇÃO AUTOMÁTICA

- **Flask:** Swagger em `/api/docs` (com Flasgger)
- **FastAPI:** Swagger em `/docs` (nativo)
- **FastAPI:** ReDoc em `/redoc` (nativo)

---

## 🔗 Próximas Leituras

- [12-FLASK_QUICKSTART_RODAR.md](12-FLASK_QUICKSTART_RODAR.md)
- [14-FASTAPI_QUICKSTART_RODAR.md](14-FASTAPI_QUICKSTART_RODAR.md)
- [18-GUIA_ADICIONAR_NOVO_MODULO.md](18-GUIA_ADICIONAR_NOVO_MODULO.md)
- [20-MODELOS_ORM_REFERENCIA.md](20-MODELOS_ORM_REFERENCIA.md)

---

**Data:** 10 de janeiro de 2026  
**Versão:** 1.0  
**Status:** ✅ Referência Completa  
**Próxima Atualização:** Quando novos endpoints forem adicionados
