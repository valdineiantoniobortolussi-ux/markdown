-- ============================================
-- ALFA ERP - SCHEMA INICIAL
-- ============================================
-- Este arquivo será executado automaticamente
-- quando o container MySQL iniciar pela primeira vez

USE alfa_erp;

-- ============================================
-- TABELAS BÁSICAS (Clientes)
-- ============================================

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    razao_social VARCHAR(300),
    cnpj VARCHAR(18) UNIQUE,
    cpf VARCHAR(14) UNIQUE,
    email VARCHAR(150),
    telefone VARCHAR(20),
    celular VARCHAR(20),
    endereco VARCHAR(300),
    numero VARCHAR(20),
    complemento VARCHAR(150),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    estado CHAR(2),
    cep VARCHAR(10),
    limite_credito DECIMAL(15,2) DEFAULT 0.00,
    credito_utilizado DECIMAL(15,2) DEFAULT 0.00,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_email (email),
    INDEX idx_ativo (ativo),
    INDEX idx_data_cadastro (data_cadastro)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- PLACEHOLDER: OUTRAS TABELAS
-- ============================================
-- As próximas tabelas serão criadas quando você
-- fornecer o DER completo do ERP:
-- - Vendas
-- - Itens de Venda
-- - NFe
-- - NFS-e
-- - Compras
-- - Itens de Compra
-- - Estoque
-- - Movimentação de Estoque
-- - Categorias
-- - Produtos
-- - Fornecedores
-- - etc...

-- ============================================
-- DADOS INICIAIS (SEED)
-- ============================================

INSERT INTO clientes (codigo, nome, email, telefone, ativo) VALUES
('CLI001', 'Cliente Teste 1', 'cliente1@teste.com', '(11) 98765-4321', TRUE),
('CLI002', 'Cliente Teste 2', 'cliente2@teste.com', '(11) 99999-8888', TRUE);

-- ============================================
-- PERMISSÕES
-- ============================================

GRANT ALL PRIVILEGES ON alfa_erp.* TO 'erp_user'@'%';
FLUSH PRIVILEGES;
