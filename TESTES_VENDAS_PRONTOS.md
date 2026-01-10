# 🧪 Testes Prontos - Módulo VENDAS

**Copie e cole os comandos curl abaixo para testar o módulo VENDAS**

---

## 🌐 Flask (Port 5000)

### 1. Criar Venda Válida
```bash
curl -X POST http://localhost:5000/api/v1/vendas \
  -H "Content-Type: application/json" \
  -d '{
    "numero_venda": "V-2024-001",
    "id_cliente": 1,
    "id_vendedor": 1,
    "itens": [
      {
        "id_produto": 1,
        "quantidade": 5,
        "preco_unitario": 100.00,
        "desconto_item": 0
      }
    ],
    "desconto": 50.00,
    "data_entrega": "2024-12-31"
  }'
```

**Esperado**: HTTP 201 Created
```json
{
  "id_venda": 1,
  "numero_venda": "V-2024-001",
  "status": "Venda criada com sucesso",
  "total": 450.00,
  "comissao": 45.00
}
```

### 2. Criar Venda - Estoque Insuficiente
```bash
curl -X POST http://localhost:5000/api/v1/vendas \
  -H "Content-Type: application/json" \
  -d '{
    "numero_venda": "V-INVALID-001",
    "id_cliente": 1,
    "id_vendedor": 1,
    "itens": [
      {
        "id_produto": 1,
        "quantidade": 99999,
        "preco_unitario": 100.00
      }
    ]
  }'
```

**Esperado**: HTTP 400 Bad Request
```json
{
  "erro": "Estoque insuficiente. Disponível: X, Solicitado: 99999"
}
```

### 3. Listar Vendas (sem filtro)
```bash
curl http://localhost:5000/api/v1/vendas?skip=0&limit=10
```

**Esperado**: HTTP 200 OK
```json
{
  "total": 1,
  "vendas": [
    {
      "id_venda": 1,
      "numero_venda": "V-2024-001",
      "data": "2024-01-15T10:30:00",
      "cliente": "Cliente Teste",
      "vendedor": "Vendedor Teste",
      "status": "CONFIRMADA",
      "total": 450.00
    }
  ]
}
```

### 4. Listar Vendas por Cliente
```bash
curl http://localhost:5000/api/v1/vendas/cliente/1
```

**Esperado**: HTTP 200 OK
```json
{
  "id_cliente": 1,
  "total_vendas": 1,
  "total_gasto": 450.00,
  "ticket_medio": 450.00,
  "ultima_compra": "2024-01-15T10:30:00",
  "vendas": [...]
}
```

### 5. Listar Comissões do Vendedor
```bash
curl http://localhost:5000/api/v1/vendas/vendedor/1
```

**Esperado**: HTTP 200 OK
```json
{
  "id_vendedor": 1,
  "total_vendas": 1,
  "total_faturamento": 450.00,
  "total_comissao": 45.00,
  "ticket_medio": 450.00,
  "vendas": [
    {
      "id_venda": 1,
      "numero_venda": "V-2024-001",
      "data": "2024-01-15T10:30:00",
      "total": 450.00,
      "comissao": 45.00
    }
  ]
}
```

### 6. Comissões por Período
```bash
curl "http://localhost:5000/api/v1/vendas/vendedor/1?data_inicio=2024-01-01&data_fim=2024-12-31"
```

### 7. Obter Venda Completa (com itens)
```bash
curl http://localhost:5000/api/v1/vendas/1
```

**Esperado**: HTTP 200 OK
```json
{
  "id_venda": 1,
  "numero_venda": "V-2024-001",
  "data_venda": "2024-01-15T10:30:00",
  "cliente": {
    "id": 1,
    "nome": "Cliente Teste",
    "cpf_cnpj": "123.456.789-00"
  },
  "vendedor": {
    "id": 1,
    "nome": "Vendedor Teste"
  },
  "itens": [
    {
      "id_item": 1,
      "produto": "Produto A",
      "quantidade": 5,
      "preco_unitario": 100.00,
      "desconto": 0,
      "subtotal": 500.00
    }
  ],
  "subtotal": 500.00,
  "desconto": 50.00,
  "total": 450.00,
  "comissao": 45.00,
  "status": "CONFIRMADA",
  "data_entrega": "2024-12-31"
}
```

### 8. Obter Comissão da Venda
```bash
curl http://localhost:5000/api/v1/vendas/1/comissao
```

**Esperado**: HTTP 200 OK
```json
{
  "id_venda": 1,
  "numero_venda": "V-2024-001",
  "vendedor": {
    "id": 1,
    "nome": "Vendedor Teste",
    "comissao_percentual": 10.0
  },
  "total_venda": 450.00,
  "comissao_percentual": 10.0,
  "valor_comissao": 45.00
}
```

### 9. Atualizar Venda
```bash
curl -X PUT http://localhost:5000/api/v1/vendas/1 \
  -H "Content-Type: application/json" \
  -d '{
    "desconto": 75.00,
    "observacoes": "Cliente solicitou prorrogação de 15 dias",
    "data_entrega": "2024-12-15"
  }'
```

**Esperado**: HTTP 200 OK
```json
{
  "id_venda": 1,
  "numero_venda": "V-2024-001",
  "status": "Venda atualizada com sucesso"
}
```

### 10. Cancelar Venda (Soft Delete)
```bash
curl -X DELETE http://localhost:5000/api/v1/vendas/1
```

**Esperado**: HTTP 200 OK
```json
{
  "id_venda": 1,
  "status": "Venda 1 cancelada com sucesso"
}
```

### 11. Cancelar Novamente (deve falhar)
```bash
curl -X DELETE http://localhost:5000/api/v1/vendas/1
```

**Esperado**: HTTP 400 Bad Request
```json
{
  "erro": "Venda 1 já foi cancelada"
}
```

### 12. Obter Venda Inexistente
```bash
curl http://localhost:5000/api/v1/vendas/99999
```

**Esperado**: HTTP 404 Not Found
```json
{
  "erro": "Venda 99999 não encontrada"
}
```

---

## ⚡ FastAPI (Port 8000)

### 1. Criar Venda Válida
```bash
curl -X POST http://localhost:8000/api/v1/vendas \
  -H "Content-Type: application/json" \
  -d '{
    "numero_venda": "V-2024-002",
    "id_cliente": 2,
    "id_vendedor": 2,
    "itens": [
      {
        "id_produto": 2,
        "quantidade": 3,
        "preco_unitario": 200.00,
        "desconto_item": 10.00
      }
    ],
    "desconto": 25.00
  }'
```

**Esperado**: HTTP 201 Created

### 2. Swagger UI (Documentação Interativa)
```
Abrir no browser: http://localhost:8000/docs
```

### 3. ReDoc (Documentação Alternativa)
```
Abrir no browser: http://localhost:8000/redoc
```

### 4. Listar Vendas
```bash
curl http://localhost:8000/api/v1/vendas?skip=0&limit=10
```

### 5. Obter Venda
```bash
curl http://localhost:8000/api/v1/vendas/1
```

### 6. Comissões
```bash
curl http://localhost:8000/api/v1/vendas/1/comissao
```

---

## 📊 Fluxo Completo de Teste

### Pré-requisitos
- [ ] MySQL rodando em docker
- [ ] Flask rodando em http://localhost:5000
- [ ] FastAPI rodando em http://localhost:8000
- [ ] Banco de dados populado com seed data

### Executar em Ordem

1. **Listar vendas iniciais**
   ```bash
   curl http://localhost:5000/api/v1/vendas
   ```

2. **Criar nova venda**
   ```bash
   curl -X POST http://localhost:5000/api/v1/vendas \
     -H "Content-Type: application/json" \
     -d '{...}'
   ```

3. **Verificar venda criada**
   ```bash
   curl http://localhost:5000/api/v1/vendas/1
   ```

4. **Verificar comissão**
   ```bash
   curl http://localhost:5000/api/v1/vendas/1/comissao
   ```

5. **Atualizar venda**
   ```bash
   curl -X PUT http://localhost:5000/api/v1/vendas/1 \
     -H "Content-Type: application/json" \
     -d '{...}'
   ```

6. **Cancelar venda**
   ```bash
   curl -X DELETE http://localhost:5000/api/v1/vendas/1
   ```

7. **Testar FastAPI com mesmos dados**
   ```bash
   curl http://localhost:8000/api/v1/vendas
   ```

---

## 🔍 Validações Esperadas

| Cenário | Esperado | HTTP |
|---------|----------|------|
| Venda válida | Criada com sucesso | 201 |
| Estoque insuficiente | EstoqueInsuficientError | 400 |
| Cliente inativo | ClienteNaoEncontradoError | 404 |
| Vendedor inativo | VendedorNaoEncontradoError | 404 |
| ID venda inválido | VendaNaoEncontradaError | 404 |
| Dados inválidos | ValidationError | 422 |
| Cancelar venda cancelada | ValueError | 400 |
| Erro desconhecido | Exception | 500 |

---

## 💾 Verificar Banco de Dados

### Listar Todas as Vendas (via MySQL)
```bash
mysql -u erp_user -p erp_password_123 -h 127.0.0.1 erp -e "SELECT * FROM vendas;"
```

### Listar Itens de Venda
```bash
mysql -u erp_user -p erp_password_123 -h 127.0.0.1 erp -e "SELECT * FROM itens_venda WHERE id_venda = 1;"
```

### Verificar Estoque
```bash
mysql -u erp_user -p erp_password_123 -h 127.0.0.1 erp -e "SELECT * FROM estoque WHERE id_produto = 1;"
```

### Verificar Crédito do Cliente
```bash
mysql -u erp_user -p erp_password_123 -h 127.0.0.1 erp -e "SELECT id_cliente, nome, credito_utilizado, credito_disponivel FROM clientes WHERE id_cliente = 1;"
```

### Verificar Movimentação de Estoque
```bash
mysql -u erp_user -p erp_password_123 -h 127.0.0.1 erp -e "SELECT * FROM movimentacao_estoque WHERE documento_referencia LIKE 'V-%';"
```

---

## 📝 Notas

- Use `localhost` ou `127.0.0.1` dependendo da sua configuração de rede
- A porta pode variar (Flask: 5000, FastAPI: 8000)
- Certifique-se de que o banco de dados está populado antes de testar
- Use ferramentas como **Postman** ou **Insomnia** para testes mais interativos
- Consulte os logs do servidor para erros detalhados

---

**Última Atualização**: 2024  
**Módulo**: VENDAS  
**Versão**: 1.0.0
