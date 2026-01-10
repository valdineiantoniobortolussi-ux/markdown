-- ============================================
-- ALFA ERP - SCHEMA COMPLETO
-- ============================================
-- Criado: 10 de janeiro de 2026
-- Database: MySQL 8.0+
-- Charset: utf8mb4_unicode_ci
-- Engine: InnoDB

DROP DATABASE IF EXISTS alfa_erp;
CREATE DATABASE IF NOT EXISTS alfa_erp 
    CHARACTER SET utf8mb4 
    COLLATE utf8mb4_unicode_ci;

USE alfa_erp;

-- ============================================
-- TABELA: CLIENTES
-- ============================================
CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    razao_social VARCHAR(300),
    tipo_pessoa ENUM('PF', 'PJ') DEFAULT 'PJ',
    cnpj VARCHAR(18) UNIQUE,
    cpf VARCHAR(14) UNIQUE,
    inscricao_estadual VARCHAR(30),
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
    credito_disponivel DECIMAL(15,2) GENERATED ALWAYS AS (limite_credito - credito_utilizado) STORED,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_email (email),
    INDEX idx_cnpj (cnpj),
    INDEX idx_cpf (cpf),
    INDEX idx_ativo (ativo),
    INDEX idx_cidade (cidade),
    INDEX idx_data_cadastro (data_cadastro)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: VENDEDORES
-- ============================================
CREATE TABLE vendedores (
    id_vendedor INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(150),
    telefone VARCHAR(20),
    cpf VARCHAR(14) UNIQUE,
    comissao_percentual DECIMAL(5,2) DEFAULT 5.00,
    meta_mensal DECIMAL(15,2) DEFAULT 0.00,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_email (email),
    INDEX idx_ativo (ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: CATEGORIAS
-- ============================================
CREATE TABLE categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    descricao TEXT,
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_ativo (ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: PRODUTOS
-- ============================================
CREATE TABLE produtos (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(300) NOT NULL,
    descricao TEXT,
    id_categoria INT NOT NULL,
    preco_custo DECIMAL(15,2) NOT NULL,
    preco_venda DECIMAL(15,2) NOT NULL,
    margem_lucro DECIMAL(5,2) GENERATED ALWAYS AS (((preco_venda - preco_custo) / preco_custo) * 100) STORED,
    estoque_minimo INT DEFAULT 10,
    estoque_maximo INT DEFAULT 1000,
    unidade_medida VARCHAR(20) DEFAULT 'UN',
    sku VARCHAR(100),
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_categoria) REFERENCES categorias(id_categoria) ON DELETE RESTRICT,
    INDEX idx_codigo (codigo),
    INDEX idx_nome (nome),
    INDEX idx_categoria (id_categoria),
    INDEX idx_sku (sku),
    INDEX idx_ativo (ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: ESTOQUE
-- ============================================
CREATE TABLE estoque (
    id_estoque INT AUTO_INCREMENT PRIMARY KEY,
    id_produto INT NOT NULL UNIQUE,
    quantidade_atual INT DEFAULT 0,
    quantidade_reservada INT DEFAULT 0,
    quantidade_disponivel INT GENERATED ALWAYS AS (quantidade_atual - quantidade_reservada) STORED,
    localizacao VARCHAR(100),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto) ON DELETE CASCADE,
    INDEX idx_produto (id_produto)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: MOVIMENTACAO_ESTOQUE
-- ============================================
CREATE TABLE movimentacao_estoque (
    id_movimentacao INT AUTO_INCREMENT PRIMARY KEY,
    id_produto INT NOT NULL,
    tipo_movimento ENUM('ENTRADA', 'SAIDA', 'AJUSTE', 'DEVOLUCAO') NOT NULL,
    quantidade INT NOT NULL,
    motivo VARCHAR(255),
    documento_referencia VARCHAR(50),
    usuario_responsavel VARCHAR(100),
    data_movimento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto) ON DELETE RESTRICT,
    INDEX idx_produto (id_produto),
    INDEX idx_tipo (tipo_movimento),
    INDEX idx_data (data_movimento)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: VENDAS
-- ============================================
CREATE TABLE vendas (
    id_venda INT AUTO_INCREMENT PRIMARY KEY,
    numero_venda VARCHAR(50) NOT NULL UNIQUE,
    id_cliente INT NOT NULL,
    id_vendedor INT NOT NULL,
    data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_venda ENUM('RASCUNHO', 'CONFIRMADA', 'CANCELADA', 'DEVOLVIDA') DEFAULT 'CONFIRMADA',
    subtotal DECIMAL(15,2) NOT NULL,
    desconto DECIMAL(15,2) DEFAULT 0.00,
    total_venda DECIMAL(15,2) NOT NULL,
    valor_comissao DECIMAL(15,2) GENERATED ALWAYS AS (total_venda * (
        SELECT comissao_percentual FROM vendedores WHERE id_vendedor = vendas.id_vendedor
    ) / 100) STORED,
    observacoes TEXT,
    data_entrega DATE,
    data_cancelamento TIMESTAMP NULL,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente) ON DELETE RESTRICT,
    FOREIGN KEY (id_vendedor) REFERENCES vendedores(id_vendedor) ON DELETE RESTRICT,
    INDEX idx_numero (numero_venda),
    INDEX idx_cliente (id_cliente),
    INDEX idx_vendedor (id_vendedor),
    INDEX idx_status (status_venda),
    INDEX idx_data_venda (data_venda)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: ITENS_VENDA
-- ============================================
CREATE TABLE itens_venda (
    id_item_venda INT AUTO_INCREMENT PRIMARY KEY,
    id_venda INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(15,2) NOT NULL,
    desconto_item DECIMAL(15,2) DEFAULT 0.00,
    subtotal DECIMAL(15,2) GENERATED ALWAYS AS (quantidade * preco_unitario - desconto_item) STORED,
    numero_serie VARCHAR(100),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_venda) REFERENCES vendas(id_venda) ON DELETE CASCADE,
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto) ON DELETE RESTRICT,
    INDEX idx_venda (id_venda),
    INDEX idx_produto (id_produto)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: FORNECEDORES
-- ============================================
CREATE TABLE fornecedores (
    id_fornecedor INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nome VARCHAR(200) NOT NULL,
    razao_social VARCHAR(300),
    cnpj VARCHAR(18) UNIQUE,
    email VARCHAR(150),
    telefone VARCHAR(20),
    endereco VARCHAR(300),
    numero VARCHAR(20),
    bairro VARCHAR(100),
    cidade VARCHAR(100),
    estado CHAR(2),
    cep VARCHAR(10),
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_codigo (codigo),
    INDEX idx_cnpj (cnpj),
    INDEX idx_ativo (ativo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: COMPRAS
-- ============================================
CREATE TABLE compras (
    id_compra INT AUTO_INCREMENT PRIMARY KEY,
    numero_compra VARCHAR(50) NOT NULL UNIQUE,
    id_fornecedor INT NOT NULL,
    data_compra TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_compra ENUM('RASCUNHO', 'CONFIRMADA', 'CANCELADA', 'RECEBIDA') DEFAULT 'CONFIRMADA',
    subtotal DECIMAL(15,2) NOT NULL,
    impostos DECIMAL(15,2) DEFAULT 0.00,
    frete DECIMAL(15,2) DEFAULT 0.00,
    desconto DECIMAL(15,2) DEFAULT 0.00,
    total_compra DECIMAL(15,2) NOT NULL,
    observacoes TEXT,
    data_entrega DATE,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_fornecedor) REFERENCES fornecedores(id_fornecedor) ON DELETE RESTRICT,
    INDEX idx_numero (numero_compra),
    INDEX idx_fornecedor (id_fornecedor),
    INDEX idx_status (status_compra),
    INDEX idx_data_compra (data_compra)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: ITENS_COMPRA
-- ============================================
CREATE TABLE itens_compra (
    id_item_compra INT AUTO_INCREMENT PRIMARY KEY,
    id_compra INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(15,2) NOT NULL,
    desconto_item DECIMAL(15,2) DEFAULT 0.00,
    subtotal DECIMAL(15,2) GENERATED ALWAYS AS (quantidade * preco_unitario - desconto_item) STORED,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_compra) REFERENCES compras(id_compra) ON DELETE CASCADE,
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto) ON DELETE RESTRICT,
    INDEX idx_compra (id_compra),
    INDEX idx_produto (id_produto)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: RECEBIMENTOS
-- ============================================
CREATE TABLE recebimentos (
    id_recebimento INT AUTO_INCREMENT PRIMARY KEY,
    id_venda INT NOT NULL,
    numero_recebimento VARCHAR(50) NOT NULL UNIQUE,
    valor_recebido DECIMAL(15,2) NOT NULL,
    data_recebimento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tipo_pagamento ENUM('DINHEIRO', 'CARTAO_CREDITO', 'CARTAO_DEBITO', 'BOLETO', 'TRANSFERENCIA', 'CHEQUE') NOT NULL,
    numero_documento VARCHAR(100),
    desconto_concedido DECIMAL(15,2) DEFAULT 0.00,
    juros_cobrado DECIMAL(15,2) DEFAULT 0.00,
    observacoes TEXT,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_venda) REFERENCES vendas(id_venda) ON DELETE RESTRICT,
    INDEX idx_venda (id_venda),
    INDEX idx_numero (numero_recebimento),
    INDEX idx_data (data_recebimento),
    INDEX idx_tipo (tipo_pagamento)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: PAGAMENTOS
-- ============================================
CREATE TABLE pagamentos (
    id_pagamento INT AUTO_INCREMENT PRIMARY KEY,
    id_compra INT NOT NULL,
    numero_pagamento VARCHAR(50) NOT NULL UNIQUE,
    valor_pago DECIMAL(15,2) NOT NULL,
    data_pagamento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tipo_pagamento ENUM('DINHEIRO', 'CARTAO_CREDITO', 'CARTAO_DEBITO', 'BOLETO', 'TRANSFERENCIA', 'CHEQUE') NOT NULL,
    numero_documento VARCHAR(100),
    desconto_obtido DECIMAL(15,2) DEFAULT 0.00,
    juros_pago DECIMAL(15,2) DEFAULT 0.00,
    observacoes TEXT,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_compra) REFERENCES compras(id_compra) ON DELETE RESTRICT,
    INDEX idx_compra (id_compra),
    INDEX idx_numero (numero_pagamento),
    INDEX idx_data (data_pagamento),
    INDEX idx_tipo (tipo_pagamento)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: NFE (Nota Fiscal Eletrônica)
-- ============================================
CREATE TABLE nfe (
    id_nfe INT AUTO_INCREMENT PRIMARY KEY,
    id_venda INT UNIQUE,
    numero_nfe VARCHAR(50) NOT NULL UNIQUE,
    serie_nfe VARCHAR(10),
    chave_acesso VARCHAR(50) UNIQUE,
    status_nfe ENUM('RASCUNHO', 'EMITIDA', 'CANCELADA', 'DEVOLVIDA') DEFAULT 'RASCUNHO',
    xml_nfe LONGBLOB,
    pdf_nfe LONGBLOB,
    protocolo_autorizacao VARCHAR(50),
    data_emissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_saida TIMESTAMP NULL,
    natureza_operacao VARCHAR(100),
    observacoes TEXT,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_venda) REFERENCES vendas(id_venda) ON DELETE SET NULL,
    INDEX idx_numero (numero_nfe),
    INDEX idx_chave (chave_acesso),
    INDEX idx_status (status_nfe),
    INDEX idx_venda (id_venda)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: NFSE (Nota Fiscal de Serviço Eletrônica)
-- ============================================
CREATE TABLE nfse (
    id_nfse INT AUTO_INCREMENT PRIMARY KEY,
    numero_nfse VARCHAR(50) NOT NULL UNIQUE,
    serie_nfse VARCHAR(10),
    rps_numero VARCHAR(50),
    id_cliente INT NOT NULL,
    data_emissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_nfse ENUM('RASCUNHO', 'EMITIDA', 'CANCELADA') DEFAULT 'RASCUNHO',
    valor_servico DECIMAL(15,2) NOT NULL,
    desconto DECIMAL(15,2) DEFAULT 0.00,
    impostos DECIMAL(15,2) DEFAULT 0.00,
    valor_liquido DECIMAL(15,2) NOT NULL,
    descricao_servico TEXT,
    xml_nfse LONGBLOB,
    pdf_nfse LONGBLOB,
    url_consulta VARCHAR(255),
    protocolo_autorizacao VARCHAR(50),
    observacoes TEXT,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente) ON DELETE RESTRICT,
    INDEX idx_numero (numero_nfse),
    INDEX idx_cliente (id_cliente),
    INDEX idx_status (status_nfse),
    INDEX idx_data (data_emissao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: CTE (Conhecimento de Transporte Eletrônico)
-- ============================================
CREATE TABLE cte (
    id_cte INT AUTO_INCREMENT PRIMARY KEY,
    numero_cte VARCHAR(50) NOT NULL UNIQUE,
    serie_cte VARCHAR(10),
    chave_acesso VARCHAR(50) UNIQUE,
    id_venda INT,
    data_emissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_cte ENUM('RASCUNHO', 'EMITIDA', 'CANCELADA') DEFAULT 'RASCUNHO',
    valor_frete DECIMAL(15,2) NOT NULL,
    valor_cte DECIMAL(15,2) NOT NULL,
    peso_total DECIMAL(10,3),
    volume_total INT,
    descricao_carga TEXT,
    xml_cte LONGBLOB,
    protocolo_autorizacao VARCHAR(50),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (id_venda) REFERENCES vendas(id_venda) ON DELETE SET NULL,
    INDEX idx_numero (numero_cte),
    INDEX idx_chave (chave_acesso),
    INDEX idx_status (status_cte),
    INDEX idx_venda (id_venda)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- TABELA: MDFE (Manifesto Eletrônico de Documento Fiscal)
-- ============================================
CREATE TABLE mdfe (
    id_mdfe INT AUTO_INCREMENT PRIMARY KEY,
    numero_mdfe VARCHAR(50) NOT NULL UNIQUE,
    serie_mdfe VARCHAR(10),
    chave_acesso VARCHAR(50) UNIQUE,
    data_emissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_mdfe ENUM('RASCUNHO', 'EMITIDA', 'CANCELADA') DEFAULT 'RASCUNHO',
    valor_total DECIMAL(15,2) NOT NULL,
    quantidade_ctes INT DEFAULT 0,
    xml_mdfe LONGBLOB,
    protocolo_autorizacao VARCHAR(50),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_numero (numero_mdfe),
    INDEX idx_chave (chave_acesso),
    INDEX idx_status (status_mdfe),
    INDEX idx_data (data_emissao)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================
-- PERMISSÕES E USUÁRIOS
-- ============================================
CREATE USER IF NOT EXISTS 'erp_user'@'%' IDENTIFIED BY 'erp_password_123';
GRANT ALL PRIVILEGES ON alfa_erp.* TO 'erp_user'@'%';
GRANT CREATE, ALTER, DROP ON alfa_erp.* TO 'erp_user'@'%';
FLUSH PRIVILEGES;

-- ============================================
-- DADOS INICIAIS (SEED)
-- ============================================

-- Inserir Categorias
INSERT INTO categorias (codigo, nome, descricao, ativo) VALUES
('CAT001', 'Eletrônicos', 'Produtos eletrônicos em geral', TRUE),
('CAT002', 'Informática', 'Computadores e periféricos', TRUE),
('CAT003', 'Acessórios', 'Acessórios diversos', TRUE),
('CAT004', 'Software', 'Softwares e licenças', TRUE),
('CAT005', 'Serviços', 'Serviços técnicos', TRUE);

-- Inserir Produtos
INSERT INTO produtos (codigo, nome, descricao, id_categoria, preco_custo, preco_venda, estoque_minimo, estoque_maximo, unidade_medida, sku, ativo) VALUES
('PROD001', 'Notebook Dell', 'Notebook Dell Inspiron 15', 2, 2000.00, 3500.00, 5, 50, 'UN', 'DELL-INS15-001', TRUE),
('PROD002', 'Mouse Logitech', 'Mouse sem fio Logitech MX Master', 3, 80.00, 150.00, 20, 200, 'UN', 'LOG-MX-MASTER', TRUE),
('PROD003', 'Teclado Mecânico', 'Teclado mecânico RGB 104 teclas', 3, 200.00, 450.00, 10, 100, 'UN', 'MECH-RGB-104', TRUE),
('PROD004', 'Monitor LG 27"', 'Monitor LG 27 polegadas Full HD', 1, 800.00, 1500.00, 3, 30, 'UN', 'LG-27-FHD', TRUE),
('PROD005', 'Webcam Logitech', 'Webcam Logitech 1080p', 3, 120.00, 250.00, 15, 150, 'UN', 'LOG-CAM-1080', TRUE),
('PROD006', 'SSD Kingston 1TB', 'SSD Kingston A2000 1TB NVMe', 1, 300.00, 600.00, 10, 100, 'UN', 'KING-SSD-1TB', TRUE),
('PROD007', 'Memória RAM 16GB', 'Memória RAM DDR4 16GB 3200MHz', 1, 200.00, 400.00, 20, 200, 'UN', 'RAM-DDR4-16GB', TRUE),
('PROD008', 'Processador i7-12700', 'Intel Core i7-12700 12ª geração', 1, 2500.00, 4000.00, 2, 20, 'UN', 'INTEL-I7-12700', TRUE),
('PROD009', 'Suporte para Monitor', 'Suporte ajustável para monitor', 3, 50.00, 120.00, 30, 300, 'UN', 'SUPORTE-MON', TRUE),
('PROD010', 'Cabos HDMI', 'Cabo HDMI 2.1 de 2 metros', 3, 15.00, 35.00, 50, 500, 'UN', 'CABLE-HDMI-2M', TRUE);

-- Inserir Estoque
INSERT INTO estoque (id_produto, quantidade_atual, quantidade_reservada, localizacao) VALUES
(1, 25, 5, 'Prateleira A1'),
(2, 80, 10, 'Prateleira B2'),
(3, 45, 8, 'Prateleira C1'),
(4, 15, 3, 'Prateleira D1'),
(5, 60, 10, 'Prateleira E1'),
(6, 50, 5, 'Prateleira F1'),
(7, 100, 20, 'Prateleira G1'),
(8, 10, 2, 'Prateleira H1'),
(9, 150, 30, 'Prateleira I1'),
(10, 300, 50, 'Prateleira J1');

-- Inserir Clientes
INSERT INTO clientes (codigo, nome, razao_social, tipo_pessoa, cnpj, email, telefone, celular, endereco, numero, bairro, cidade, estado, cep, limite_credito, ativo) VALUES
('CLI001', 'João Silva', 'Silva Comércio LTDA', 'PJ', '12.345.678/0001-90', 'joao@silva.com', '(11) 3000-0000', '(11) 98765-4321', 'Rua A', '100', 'Centro', 'São Paulo', 'SP', '01310-100', 10000.00, TRUE),
('CLI002', 'Maria Santos', 'Santos Tecnologia LTDA', 'PJ', '98.765.432/0001-12', 'maria@santos.com', '(11) 3000-0001', '(11) 99876-5432', 'Rua B', '200', 'Vila Mariana', 'São Paulo', 'SP', '04010-030', 15000.00, TRUE),
('CLI003', 'Pedro Oliveira', NULL, 'PF', NULL, 'pedro@email.com', '(11) 3000-0002', '(11) 97654-3210', 'Rua C', '300', 'Pinheiros', 'São Paulo', 'SP', '05429-000', 5000.00, TRUE),
('CLI004', 'Ana Costa', 'Costa Import Export LTDA', 'PJ', '45.678.901/0001-34', 'ana@costa.com', '(21) 3000-0003', '(21) 98765-4321', 'Rua D', '400', 'Copacabana', 'Rio de Janeiro', 'RJ', '20040-020', 20000.00, TRUE),
('CLI005', 'Carlos Ferreira', NULL, 'PF', NULL, 'carlos@email.com', '(31) 3000-0004', '(31) 99876-5432', 'Rua E', '500', 'Funcionários', 'Belo Horizonte', 'MG', '30140-071', 3000.00, TRUE);

-- Inserir Vendedores
INSERT INTO vendedores (codigo, nome, email, telefone, cpf, comissao_percentual, meta_mensal, ativo) VALUES
('VEND001', 'Paulo Sales', 'paulo@sales.com', '(11) 98765-4321', '123.456.789-01', 5.00, 50000.00, TRUE),
('VEND002', 'Fernanda Gomes', 'fernanda@sales.com', '(11) 99876-5432', '234.567.890-12', 6.00, 60000.00, TRUE),
('VEND003', 'Roberto Costa', 'roberto@sales.com', '(11) 97654-3210', '345.678.901-23', 5.50, 55000.00, TRUE),
('VEND004', 'Juliana Alves', 'juliana@sales.com', '(11) 96543-2109', '456.789.012-34', 7.00, 70000.00, TRUE);

-- Inserir Fornecedores
INSERT INTO fornecedores (codigo, nome, razao_social, cnpj, email, telefone, endereco, numero, bairro, cidade, estado, cep, ativo) VALUES
('FORN001', 'Dell Brasil', 'Dell Computadores Brasil LTDA', '00.000.000/0001-91', 'vendas@dell.com.br', '(11) 3000-0100', 'Avenida Brasil', '1000', 'Água Branca', 'São Paulo', 'SP', '05006-000', TRUE),
('FORN002', 'Logitech Distribuidora', 'Logitech Brasil Distribuidora LTDA', '11.111.111/0001-11', 'contato@logitech.com.br', '(11) 3000-0101', 'Avenida Paulista', '2000', 'Bela Vista', 'São Paulo', 'SP', '01311-100', TRUE),
('FORN003', 'Kingston Distribuições', 'Kingston Eletrônicos Distribuições LTDA', '22.222.222/0001-22', 'vendas@kingston.com.br', '(21) 3000-0102', 'Rua da Assembléia', '100', 'Centro', 'Rio de Janeiro', 'RJ', '20040-020', TRUE),
('FORN004', 'Intel Brasil', 'Intel Corporation Brasil LTDA', '33.333.333/0001-33', 'contato@intel.com.br', '(31) 3000-0103', 'Avenida Getúlio Vargas', '1500', 'Funcionários', 'Belo Horizonte', 'MG', '30140-071', TRUE);

-- Inserir Vendas
INSERT INTO vendas (numero_venda, id_cliente, id_vendedor, data_venda, status_venda, subtotal, desconto, total_venda, observacoes) VALUES
('V001', 1, 1, '2026-01-05', 'CONFIRMADA', 3500.00, 0.00, 3500.00, 'Venda confirmada'),
('V002', 2, 2, '2026-01-06', 'CONFIRMADA', 4950.00, 249.50, 4700.50, 'Desconto de 5%'),
('V003', 3, 3, '2026-01-07', 'CONFIRMADA', 800.00, 0.00, 800.00, 'Compra de acessórios'),
('V004', 4, 4, '2026-01-08', 'CONFIRMADA', 8500.00, 425.00, 8075.00, 'Desconto de 5%'),
('V005', 5, 1, '2026-01-09', 'CONFIRMADA', 1500.00, 75.00, 1425.00, 'Cliente VIP');

-- Inserir Itens de Venda
INSERT INTO itens_venda (id_venda, id_produto, quantidade, preco_unitario, desconto_item) VALUES
(1, 1, 1, 3500.00, 0.00),
(2, 4, 2, 1500.00, 0.00),
(2, 5, 2, 250.00, 49.50),
(3, 2, 2, 150.00, 0.00),
(3, 3, 1, 450.00, 50.00),
(4, 1, 2, 3500.00, 0.00),
(4, 7, 1, 400.00, 0.00),
(5, 6, 1, 600.00, 75.00),
(5, 10, 4, 35.00, 0.00);

-- Inserir Compras
INSERT INTO compras (numero_compra, id_fornecedor, data_compra, status_compra, subtotal, impostos, frete, desconto, total_compra, observacoes) VALUES
('C001', 1, '2026-01-02', 'CONFIRMADA', 7000.00, 1400.00, 200.00, 0.00, 8600.00, 'Compra de notebooks'),
('C002', 2, '2026-01-03', 'CONFIRMADA', 1500.00, 300.00, 50.00, 0.00, 1850.00, 'Compra de periféricos'),
('C003', 3, '2026-01-04', 'CONFIRMADA', 3000.00, 600.00, 100.00, 0.00, 3700.00, 'Compra de SSDs'),
('C004', 4, '2026-01-05', 'CONFIRMADA', 5000.00, 1000.00, 150.00, 0.00, 6150.00, 'Compra de processadores');

-- Inserir Itens de Compra
INSERT INTO itens_compra (id_compra, id_produto, quantidade, preco_unitario, desconto_item) VALUES
(1, 1, 2, 2000.00, 0.00),
(1, 7, 5, 200.00, 0.00),
(2, 2, 10, 80.00, 0.00),
(2, 5, 5, 120.00, 0.00),
(3, 6, 10, 300.00, 0.00),
(4, 8, 2, 2500.00, 0.00);

-- Inserir Recebimentos
INSERT INTO recebimentos (id_venda, numero_recebimento, valor_recebido, data_recebimento, tipo_pagamento, numero_documento, desconto_concedido) VALUES
(1, 'REC001', 3500.00, '2026-01-05', 'TRANSFERENCIA', 'TRANSFERENCIA-001', 0.00),
(2, 'REC002', 4700.50, '2026-01-06', 'BOLETO', 'BOL-000001', 0.00),
(3, 'REC003', 800.00, '2026-01-07', 'DINHEIRO', 'DINHEIRO-001', 0.00),
(4, 'REC004', 8075.00, '2026-01-08', 'CARTAO_CREDITO', 'VISA-****-1234', 0.00),
(5, 'REC005', 1425.00, '2026-01-09', 'TRANSFERENCIA', 'TRANSFERENCIA-002', 0.00);

-- Inserir Pagamentos
INSERT INTO pagamentos (id_compra, numero_pagamento, valor_pago, data_pagamento, tipo_pagamento, numero_documento) VALUES
(1, 'PAG001', 8600.00, '2026-01-02', 'TRANSFERENCIA', 'TRANSFERENCIA-001'),
(2, 'PAG002', 1850.00, '2026-01-03', 'BOLETO', 'BOL-000001'),
(3, 'PAG003', 3700.00, '2026-01-04', 'TRANSFERENCIA', 'TRANSFERENCIA-002'),
(4, 'PAG004', 6150.00, '2026-01-05', 'CARTAO_DEBITO', 'MASTERCARD-****-5678');

-- ============================================
-- ÍNDICES ADICIONAIS PARA PERFORMANCE
-- ============================================
CREATE INDEX idx_vendas_total ON vendas(total_venda);
CREATE INDEX idx_vendas_periodo ON vendas(data_venda, status_venda);
CREATE INDEX idx_estoque_critico ON estoque(quantidade_disponivel);
CREATE INDEX idx_compras_periodo ON compras(data_compra, status_compra);
CREATE INDEX idx_recebimentos_periodo ON recebimentos(data_recebimento, tipo_pagamento);
CREATE INDEX idx_pagamentos_periodo ON pagamentos(data_pagamento, tipo_pagamento);

-- ============================================
-- VIEWS ÚTEIS
-- ============================================

-- View: Resumo de Vendas por Vendedor
CREATE OR REPLACE VIEW vw_vendas_por_vendedor AS
SELECT 
    v.id_vendedor,
    vend.nome as vendedor,
    COUNT(v.id_venda) as total_vendas,
    SUM(v.total_venda) as valor_total,
    SUM(v.valor_comissao) as comissao_total,
    AVG(v.total_venda) as ticket_medio
FROM vendas v
JOIN vendedores vend ON v.id_vendedor = vend.id_vendedor
WHERE v.status_venda != 'CANCELADA'
GROUP BY v.id_vendedor, vend.nome;

-- View: Produtos com Estoque Crítico
CREATE OR REPLACE VIEW vw_estoque_critico AS
SELECT 
    p.id_produto,
    p.codigo,
    p.nome,
    e.quantidade_atual,
    p.estoque_minimo,
    (p.estoque_minimo - e.quantidade_atual) as falta
FROM produtos p
JOIN estoque e ON p.id_produto = e.id_produto
WHERE e.quantidade_atual < p.estoque_minimo
ORDER BY falta DESC;

-- View: Clientes com Maior Débito
CREATE OR REPLACE VIEW vw_clientes_maior_debito AS
SELECT 
    c.id_cliente,
    c.codigo,
    c.nome,
    c.limite_credito,
    c.credito_utilizado,
    c.credito_disponivel,
    ROUND((c.credito_utilizado / c.limite_credito) * 100, 2) as percentual_uso
FROM clientes c
WHERE c.ativo = TRUE AND c.limite_credito > 0
ORDER BY c.credito_utilizado DESC;

-- View: Faturamento Diário
CREATE OR REPLACE VIEW vw_faturamento_diario AS
SELECT 
    DATE(v.data_venda) as data,
    COUNT(v.id_venda) as num_vendas,
    SUM(v.total_venda) as faturamento,
    AVG(v.total_venda) as ticket_medio,
    SUM(v.valor_comissao) as comissoes
FROM vendas v
WHERE v.status_venda != 'CANCELADA'
GROUP BY DATE(v.data_venda)
ORDER BY data DESC;
