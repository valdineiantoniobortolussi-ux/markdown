-- ============================================
-- ALFA ERP - DADOS ADICIONAIS (POPULAÇÃO)
-- ============================================
-- Este arquivo popula mais dados para testes

USE alfa_erp;

-- Inserir mais categorias
INSERT INTO categorias (codigo, nome, descricao, ativo) VALUES
('CAT006', 'Componentes', 'Componentes e peças internas', TRUE),
('CAT007', 'Periféricos', 'Periféricos diversos', TRUE),
('CAT008', 'Cabos e Conectores', 'Cabos, conectores e adaptadores', TRUE),
('CAT009', 'Impressoras', 'Impressoras e multifuncionais', TRUE),
('CAT010', 'Tablets e Smartphones', 'Tablets, smartphones e acessórios', TRUE);

-- Inserir mais produtos
INSERT INTO produtos (codigo, nome, descricao, id_categoria, preco_custo, preco_venda, estoque_minimo, estoque_maximo, unidade_medida, sku, ativo) VALUES
('PROD011', 'Impressora HP LaserJet', 'Impressora HP LaserJet M404n', 9, 1200.00, 2500.00, 2, 20, 'UN', 'HP-LJ-M404N', TRUE),
('PROD012', 'Placa Mãe ASUS', 'Placa Mãe ASUS Prime B550', 6, 600.00, 1200.00, 3, 30, 'UN', 'ASUS-B550', TRUE),
('PROD013', 'Ventilador de Ar Cond', 'Ventilador para refrigeração', 7, 80.00, 200.00, 10, 100, 'UN', 'VENT-AR-1', TRUE),
('PROD014', 'Bateria Nobreak', 'Bateria para Nobreak 2000VA', 1, 400.00, 800.00, 5, 50, 'UN', 'BAT-NOBREAK-2K', TRUE),
('PROD015', 'Licença Windows 11 Pro', 'Chave de licença Windows 11 Pro', 4, 300.00, 800.00, 20, 200, 'UN', 'SOFT-WIN11-PRO', TRUE),
('PROD016', 'Samsung Galaxy S23', 'Samsung Galaxy S23 128GB', 10, 2500.00, 4500.00, 5, 50, 'UN', 'SAM-S23-128', TRUE),
('PROD017', 'iPad Air 11"', 'iPad Air 11 polegadas 256GB', 10, 3000.00, 5500.00, 3, 30, 'UN', 'APPLE-IPAD-11', TRUE),
('PROD018', 'Adaptador USB-C', 'Adaptador USB-C para HDMI', 8, 30.00, 80.00, 50, 500, 'UN', 'ADP-USB-C-HDMI', TRUE),
('PROD019', 'Carregador Rápido 65W', 'Carregador Rápido 65W USB-C', 8, 50.00, 120.00, 30, 300, 'UN', 'CHG-65W-USB-C', TRUE),
('PROD020', 'Capa Protetora Notebook', 'Capa protetora de neoprene para notebook', 3, 40.00, 100.00, 40, 400, 'UN', 'CAPA-NB', TRUE);

-- Inserir estoque para novos produtos
INSERT INTO estoque (id_produto, quantidade_atual, quantidade_reservada, localizacao) VALUES
(11, 12, 2, 'Prateleira K1'),
(12, 20, 3, 'Prateleira L1'),
(13, 70, 12, 'Prateleira M1'),
(14, 25, 4, 'Prateleira N1'),
(15, 100, 20, 'Prateleira O1'),
(16, 35, 5, 'Prateleira P1'),
(17, 15, 2, 'Prateleira Q1'),
(18, 200, 40, 'Prateleira R1'),
(19, 120, 25, 'Prateleira S1'),
(20, 250, 50, 'Prateleira T1');

-- Inserir mais clientes
INSERT INTO clientes (codigo, nome, razao_social, tipo_pessoa, cnpj, email, telefone, celular, endereco, numero, bairro, cidade, estado, cep, limite_credito, ativo) VALUES
('CLI006', 'Empresa XYZ', 'XYZ Comércio LTDA', 'PJ', '56.789.012/0001-45', 'contato@xyz.com', '(85) 3000-0005', '(85) 98765-4321', 'Rua F', '600', 'Aldeota', 'Fortaleza', 'CE', '60130-160', 25000.00, TRUE),
('CLI007', 'TechStore Brasil', 'TechStore Distribuidora LTDA', 'PJ', '67.890.123/0001-56', 'vendas@techstore.com.br', '(48) 3000-0006', '(48) 99876-5432', 'Rua G', '700', 'Centro', 'Florianópolis', 'SC', '88015-100', 30000.00, TRUE),
('CLI008', 'Local Shop', NULL, 'PF', NULL, 'localshop@email.com', '(65) 3000-0007', '(65) 97654-3210', 'Rua H', '800', 'Goiabeiras', 'Cuiabá', 'MT', '78040-350', 5000.00, TRUE),
('CLI009', 'Premium Solutions', 'Premium Solutions Consultoria LTDA', 'PJ', '78.901.234/0001-67', 'info@premium.com.br', '(64) 3000-0008', '(64) 98765-4321', 'Rua I', '900', 'Setor Central', 'Goiânia', 'GO', '74000-100', 35000.00, TRUE),
('CLI010', 'David Ferreira', NULL, 'PF', NULL, 'david.ferreira@email.com', '(62) 3000-0009', '(62) 99876-5432', 'Rua J', '1000', 'Asa Norte', 'Brasília', 'DF', '70800-100', 2000.00, TRUE);

-- Inserir mais vendedores
INSERT INTO vendedores (codigo, nome, email, telefone, cpf, comissao_percentual, meta_mensal, ativo) VALUES
('VEND005', 'Mariana Silva', 'mariana@sales.com', '(11) 96543-2109', '567.890.123-45', 6.50, 65000.00, TRUE),
('VEND006', 'Gustavo Mendes', 'gustavo@sales.com', '(11) 95432-1098', '678.901.234-56', 5.50, 55000.00, TRUE),
('VEND007', 'Beatriz Ramos', 'beatriz@sales.com', '(11) 94321-0987', '789.012.345-67', 7.00, 70000.00, TRUE),
('VEND008', 'Lucas Pereira', 'lucas@sales.com', '(11) 93210-9876', '890.123.456-78', 5.00, 50000.00, TRUE);

-- Inserir mais fornecedores
INSERT INTO fornecedores (codigo, nome, razao_social, cnpj, email, telefone, endereco, numero, bairro, cidade, estado, cep, ativo) VALUES
('FORN005', 'ASUS Latin America', 'ASUS Latin America LTDA', '44.444.444/0001-44', 'vendas@asus.com.br', '(11) 3000-0104', 'Avenida Imigrantes', '3000', 'Mooca', 'São Paulo', 'SP', '03170-000', TRUE),
('FORN006', 'Samsung Distribuidora', 'Samsung Eletrônicos Distribuidora LTDA', '55.555.555/0001-55', 'contato@samsung.com.br', '(21) 3000-0105', 'Rua da Lapa', '500', 'Lapa', 'Rio de Janeiro', 'RJ', '20021-180', TRUE),
('FORN007', 'Apple Brasil', 'Apple Computer Brasil LTDA', '66.666.666/0001-66', 'vendas@apple.com.br', '(11) 3000-0106', 'Avenida Berrini', '1500', 'Brooklin', 'São Paulo', 'SP', '04571-130', TRUE),
('FORN008', 'Epson Distribuidora', 'Epson Brasil Distribuidora LTDA', '77.777.777/0001-77', 'contato@epson.com.br', '(31) 3000-0107', 'Avenida Getúlio Vargas', '2000', 'Lourdes', 'Belo Horizonte', 'MG', '30130-100', TRUE);

-- Inserir mais vendas
INSERT INTO vendas (numero_venda, id_cliente, id_vendedor, data_venda, status_venda, subtotal, desconto, total_venda, observacoes) VALUES
('V006', 6, 5, '2026-01-10', 'CONFIRMADA', 5000.00, 250.00, 4750.00, 'Venda para empresa'),
('V007', 7, 6, '2026-01-11', 'CONFIRMADA', 12000.00, 0.00, 12000.00, 'Grande venda'),
('V008', 8, 7, '2026-01-12', 'CONFIRMADA', 2500.00, 125.00, 2375.00, 'Desconto de 5%'),
('V009', 9, 8, '2026-01-13', 'CONFIRMADA', 15000.00, 750.00, 14250.00, 'Desconto de 5%'),
('V010', 10, 1, '2026-01-14', 'CONFIRMADA', 3000.00, 150.00, 2850.00, 'Cliente regular');

-- Inserir itens para novas vendas
INSERT INTO itens_venda (id_venda, id_produto, quantidade, preco_unitario, desconto_item) VALUES
(6, 11, 2, 2500.00, 0.00),
(6, 9, 10, 120.00, 0.00),
(6, 13, 5, 200.00, 250.00),
(7, 16, 3, 4500.00, 0.00),
(7, 17, 2, 5500.00, 0.00),
(7, 2, 5, 150.00, 0.00),
(8, 12, 1, 1200.00, 0.00),
(8, 15, 2, 800.00, 75.00),
(8, 19, 10, 120.00, 45.00),
(9, 1, 3, 3500.00, 0.00),
(9, 14, 1, 800.00, 0.00),
(9, 18, 20, 80.00, 0.00),
(10, 20, 5, 100.00, 50.00),
(10, 9, 15, 120.00, 100.00);

-- Inserir mais compras
INSERT INTO compras (numero_compra, id_fornecedor, data_compra, status_compra, subtotal, impostos, frete, desconto, total_compra, observacoes) VALUES
('C005', 5, '2026-01-06', 'CONFIRMADA', 4000.00, 800.00, 150.00, 0.00, 4950.00, 'Placa mãe e processador'),
('C006', 6, '2026-01-07', 'CONFIRMADA', 9000.00, 1800.00, 300.00, 0.00, 11100.00, 'Smartphones'),
('C007', 7, '2026-01-08', 'CONFIRMADA', 8000.00, 1600.00, 250.00, 0.00, 9850.00, 'iPads'),
('C008', 8, '2026-01-09', 'CONFIRMADA', 2400.00, 480.00, 100.00, 0.00, 2980.00, 'Impressoras');

-- Inserir itens de compra adicionais
INSERT INTO itens_compra (id_compra, id_produto, quantidade, preco_unitario, desconto_item) VALUES
(5, 12, 4, 600.00, 0.00),
(5, 8, 2, 2500.00, 0.00),
(6, 16, 3, 2500.00, 0.00),
(6, 17, 2, 3000.00, 0.00),
(7, 17, 2, 3000.00, 0.00),
(7, 18, 10, 30.00, 0.00),
(8, 11, 2, 1200.00, 0.00);

-- Inserir mais movimentações de estoque
INSERT INTO movimentacao_estoque (id_produto, tipo_movimento, quantidade, motivo, documento_referencia, usuario_responsavel) VALUES
(1, 'SAIDA', 2, 'Venda', 'V001', 'SISTEMA'),
(2, 'ENTRADA', 10, 'Devolução de cliente', 'DEV001', 'GERENTE'),
(3, 'AJUSTE', 3, 'Acerto de inventário', 'INV001', 'GERENTE'),
(4, 'SAIDA', 1, 'Venda', 'V002', 'SISTEMA'),
(5, 'ENTRADA', 5, 'Reposição', 'C002', 'SISTEMA'),
(6, 'SAIDA', 1, 'Venda', 'V003', 'SISTEMA'),
(7, 'SAIDA', 1, 'Venda', 'V002', 'SISTEMA'),
(8, 'ENTRADA', 2, 'Compra', 'C005', 'SISTEMA'),
(9, 'SAIDA', 5, 'Venda', 'V004', 'SISTEMA'),
(10, 'SAIDA', 20, 'Venda', 'V002', 'SISTEMA');

-- Inserir mais recebimentos
INSERT INTO recebimentos (id_venda, numero_recebimento, valor_recebido, data_recebimento, tipo_pagamento, numero_documento, desconto_concedido) VALUES
(6, 'REC006', 4750.00, '2026-01-10', 'BOLETO', 'BOL-000002', 0.00),
(7, 'REC007', 12000.00, '2026-01-11', 'TRANSFERENCIA', 'TRANSFERENCIA-003', 0.00),
(8, 'REC008', 2375.00, '2026-01-12', 'CARTAO_CREDITO', 'VISA-****-5678', 0.00),
(9, 'REC009', 14250.00, '2026-01-13', 'BOLETO', 'BOL-000003', 0.00),
(10, 'REC010', 2850.00, '2026-01-14', 'DINHEIRO', 'DINHEIRO-002', 0.00);

-- Inserir mais pagamentos
INSERT INTO pagamentos (id_compra, numero_pagamento, valor_pago, data_pagamento, tipo_pagamento, numero_documento) VALUES
(5, 'PAG005', 4950.00, '2026-01-06', 'BOLETO', 'BOL-000004'),
(6, 'PAG006', 11100.00, '2026-01-07', 'TRANSFERENCIA', 'TRANSFERENCIA-004'),
(7, 'PAG007', 9850.00, '2026-01-08', 'BOLETO', 'BOL-000005'),
(8, 'PAG008', 2980.00, '2026-01-09', 'CARTAO_DEBITO', 'ELO-****-9012');

-- ============================================
-- FIM DOS DADOS ADICIONAIS
-- ============================================
