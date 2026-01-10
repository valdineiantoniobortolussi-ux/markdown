"""
Modelos ERP para Alfa ERP FastAPI - COMPLETO
Todas as tabelas principais do ERP com SQLAlchemy puro
"""
from datetime import datetime
from typing import Optional, List
from decimal import Decimal

from sqlalchemy import (
    Column, Integer, String, Text, DateTime, Date, Boolean, Numeric,
    ForeignKey, Index, LONGBLOB
)
from sqlalchemy.orm import declarative_base, relationship

from alfa_erp_fastapi_opt.database import Base

# ============================================
# TABELAS E RELACIONAMENTOS
# ============================================

class Categoria(Base):
    """Modelo de Categoria de Produtos"""
    __tablename__ = "categorias"

    id_categoria = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False, index=True)
    nome = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    produtos = relationship("Produto", back_populates="categoria", cascade="all, delete-orphan")


class Produto(Base):
    """Modelo de Produto"""
    __tablename__ = "produtos"

    id_produto = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False, index=True)
    nome = Column(String(300), nullable=False, index=True)
    descricao = Column(Text, nullable=True)
    id_categoria = Column(Integer, ForeignKey("categorias.id_categoria"), nullable=False, index=True)
    preco_custo = Column(Numeric(15, 2), nullable=False)
    preco_venda = Column(Numeric(15, 2), nullable=False)
    margem_lucro = Column(Numeric(5, 2), nullable=True)
    estoque_minimo = Column(Integer, default=10)
    estoque_maximo = Column(Integer, default=1000)
    unidade_medida = Column(String(20), default="UN")
    sku = Column(String(100), index=True, nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_categoria", "id_categoria"),
    )

    # Relacionamentos
    categoria = relationship("Categoria", back_populates="produtos")
    estoque = relationship("Estoque", back_populates="produto", uselist=False, cascade="all, delete-orphan")
    itens_venda = relationship("ItemVenda", back_populates="produto", cascade="all, delete-orphan")
    itens_compra = relationship("ItemCompra", back_populates="produto", cascade="all, delete-orphan")
    movimentacoes = relationship("MovimentacaoEstoque", back_populates="produto", cascade="all, delete-orphan")


class Estoque(Base):
    """Modelo de Estoque"""
    __tablename__ = "estoque"

    id_estoque = Column(Integer, primary_key=True, index=True)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), nullable=False, unique=True, index=True)
    quantidade_atual = Column(Integer, default=0)
    quantidade_reservada = Column(Integer, default=0)
    quantidade_disponivel = Column(Integer, nullable=True)
    localizacao = Column(String(100), nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    produto = relationship("Produto", back_populates="estoque")


class MovimentacaoEstoque(Base):
    """Modelo de Movimentação de Estoque"""
    __tablename__ = "movimentacao_estoque"

    id_movimentacao = Column(Integer, primary_key=True, index=True)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), nullable=False, index=True)
    tipo_movimento = Column(String(50), nullable=False, index=True)
    quantidade = Column(Integer, nullable=False)
    motivo = Column(String(255), nullable=True)
    documento_referencia = Column(String(50), nullable=True)
    usuario_responsavel = Column(String(100), nullable=True)
    data_movimento = Column(DateTime, default=datetime.utcnow, index=True)

    # Relacionamentos
    produto = relationship("Produto", back_populates="movimentacoes")


class Vendedor(Base):
    """Modelo de Vendedor"""
    __tablename__ = "vendedores"

    id_vendedor = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False, index=True)
    nome = Column(String(200), nullable=False)
    email = Column(String(150), index=True, nullable=True)
    telefone = Column(String(20), nullable=True)
    cpf = Column(String(14), unique=True, nullable=True)
    comissao_percentual = Column(Numeric(5, 2), default=5.00)
    meta_mensal = Column(Numeric(15, 2), default=0.00)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    vendas = relationship("Venda", back_populates="vendedor", cascade="all, delete-orphan")


class Cliente(Base):
    """Modelo de Cliente"""
    __tablename__ = "clientes"

    id_cliente = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False, index=True)
    nome = Column(String(200), nullable=False)
    razao_social = Column(String(300), nullable=True)
    tipo_pessoa = Column(String(2), default="PJ")
    cnpj = Column(String(18), unique=True, nullable=True, index=True)
    cpf = Column(String(14), unique=True, nullable=True, index=True)
    inscricao_estadual = Column(String(30), nullable=True)
    email = Column(String(150), nullable=True, index=True)
    telefone = Column(String(20), nullable=True)
    celular = Column(String(20), nullable=True)
    endereco = Column(String(300), nullable=True)
    numero = Column(String(20), nullable=True)
    complemento = Column(String(150), nullable=True)
    bairro = Column(String(100), nullable=True)
    cidade = Column(String(100), nullable=True, index=True)
    estado = Column(String(2), nullable=True)
    cep = Column(String(10), nullable=True)
    limite_credito = Column(Numeric(15, 2), default=0.00)
    credito_utilizado = Column(Numeric(15, 2), default=0.00)
    credito_disponivel = Column(Numeric(15, 2), nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow, index=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_cidade_ativo", "cidade", "ativo"),
    )

    # Relacionamentos
    vendas = relationship("Venda", back_populates="cliente", cascade="all, delete-orphan")


class Venda(Base):
    """Modelo de Venda"""
    __tablename__ = "vendas"

    id_venda = Column(Integer, primary_key=True, index=True)
    numero_venda = Column(String(50), unique=True, nullable=False, index=True)
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"), nullable=False, index=True)
    id_vendedor = Column(Integer, ForeignKey("vendedores.id_vendedor"), nullable=False, index=True)
    data_venda = Column(DateTime, default=datetime.utcnow, index=True)
    status_venda = Column(String(20), default="CONFIRMADA", index=True)
    subtotal = Column(Numeric(15, 2), nullable=False)
    desconto = Column(Numeric(15, 2), default=0.00)
    total_venda = Column(Numeric(15, 2), nullable=False)
    valor_comissao = Column(Numeric(15, 2), nullable=True)
    observacoes = Column(Text, nullable=True)
    data_entrega = Column(Date, nullable=True)
    data_cancelamento = Column(DateTime, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_vendas_periodo", "data_venda", "status_venda"),
    )

    # Relacionamentos
    cliente = relationship("Cliente", back_populates="vendas")
    vendedor = relationship("Vendedor", back_populates="vendas")
    itens = relationship("ItemVenda", back_populates="venda", cascade="all, delete-orphan")
    recebimentos = relationship("Recebimento", back_populates="venda", cascade="all, delete-orphan")
    nfe = relationship("NFe", back_populates="venda", uselist=False, cascade="all, delete-orphan")
    cte = relationship("CTE", back_populates="venda", cascade="all, delete-orphan")


class ItemVenda(Base):
    """Modelo de Item de Venda"""
    __tablename__ = "itens_venda"

    id_item_venda = Column(Integer, primary_key=True, index=True)
    id_venda = Column(Integer, ForeignKey("vendas.id_venda"), nullable=False, index=True)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), nullable=False, index=True)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Numeric(15, 2), nullable=False)
    desconto_item = Column(Numeric(15, 2), default=0.00)
    subtotal = Column(Numeric(15, 2), nullable=True)
    numero_serie = Column(String(100), nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = relationship("Venda", back_populates="itens")
    produto = relationship("Produto", back_populates="itens_venda")


class Fornecedor(Base):
    """Modelo de Fornecedor"""
    __tablename__ = "fornecedores"

    id_fornecedor = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=False, index=True)
    nome = Column(String(200), nullable=False)
    razao_social = Column(String(300), nullable=True)
    cnpj = Column(String(18), unique=True, nullable=True, index=True)
    email = Column(String(150), nullable=True)
    telefone = Column(String(20), nullable=True)
    endereco = Column(String(300), nullable=True)
    numero = Column(String(20), nullable=True)
    bairro = Column(String(100), nullable=True)
    cidade = Column(String(100), nullable=True)
    estado = Column(String(2), nullable=True)
    cep = Column(String(10), nullable=True)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    compras = relationship("Compra", back_populates="fornecedor", cascade="all, delete-orphan")


class Compra(Base):
    """Modelo de Compra"""
    __tablename__ = "compras"

    id_compra = Column(Integer, primary_key=True, index=True)
    numero_compra = Column(String(50), unique=True, nullable=False, index=True)
    id_fornecedor = Column(Integer, ForeignKey("fornecedores.id_fornecedor"), nullable=False, index=True)
    data_compra = Column(DateTime, default=datetime.utcnow, index=True)
    status_compra = Column(String(20), default="CONFIRMADA", index=True)
    subtotal = Column(Numeric(15, 2), nullable=False)
    impostos = Column(Numeric(15, 2), default=0.00)
    frete = Column(Numeric(15, 2), default=0.00)
    desconto = Column(Numeric(15, 2), default=0.00)
    total_compra = Column(Numeric(15, 2), nullable=False)
    observacoes = Column(Text, nullable=True)
    data_entrega = Column(Date, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_compras_periodo", "data_compra", "status_compra"),
    )

    # Relacionamentos
    fornecedor = relationship("Fornecedor", back_populates="compras")
    itens = relationship("ItemCompra", back_populates="compra", cascade="all, delete-orphan")
    pagamentos = relationship("Pagamento", back_populates="compra", cascade="all, delete-orphan")


class ItemCompra(Base):
    """Modelo de Item de Compra"""
    __tablename__ = "itens_compra"

    id_item_compra = Column(Integer, primary_key=True, index=True)
    id_compra = Column(Integer, ForeignKey("compras.id_compra"), nullable=False, index=True)
    id_produto = Column(Integer, ForeignKey("produtos.id_produto"), nullable=False, index=True)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Numeric(15, 2), nullable=False)
    desconto_item = Column(Numeric(15, 2), default=0.00)
    subtotal = Column(Numeric(15, 2), nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    compra = relationship("Compra", back_populates="itens")
    produto = relationship("Produto", back_populates="itens_compra")


class Recebimento(Base):
    """Modelo de Recebimento (Pagamento de Venda)"""
    __tablename__ = "recebimentos"

    id_recebimento = Column(Integer, primary_key=True, index=True)
    id_venda = Column(Integer, ForeignKey("vendas.id_venda"), nullable=False, index=True)
    numero_recebimento = Column(String(50), unique=True, nullable=False, index=True)
    valor_recebido = Column(Numeric(15, 2), nullable=False)
    data_recebimento = Column(DateTime, default=datetime.utcnow, index=True)
    tipo_pagamento = Column(String(50), nullable=False, index=True)
    numero_documento = Column(String(100), nullable=True)
    desconto_concedido = Column(Numeric(15, 2), default=0.00)
    juros_cobrado = Column(Numeric(15, 2), default=0.00)
    observacoes = Column(Text, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_recebimentos_periodo", "data_recebimento", "tipo_pagamento"),
    )

    # Relacionamentos
    venda = relationship("Venda", back_populates="recebimentos")


class Pagamento(Base):
    """Modelo de Pagamento (Pagamento de Compra)"""
    __tablename__ = "pagamentos"

    id_pagamento = Column(Integer, primary_key=True, index=True)
    id_compra = Column(Integer, ForeignKey("compras.id_compra"), nullable=False, index=True)
    numero_pagamento = Column(String(50), unique=True, nullable=False, index=True)
    valor_pago = Column(Numeric(15, 2), nullable=False)
    data_pagamento = Column(DateTime, default=datetime.utcnow, index=True)
    tipo_pagamento = Column(String(50), nullable=False, index=True)
    numero_documento = Column(String(100), nullable=True)
    desconto_obtido = Column(Numeric(15, 2), default=0.00)
    juros_pago = Column(Numeric(15, 2), default=0.00)
    observacoes = Column(Text, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        Index("idx_pagamentos_periodo", "data_pagamento", "tipo_pagamento"),
    )

    # Relacionamentos
    compra = relationship("Compra", back_populates="pagamentos")


class NFe(Base):
    """Modelo de Nota Fiscal Eletrônica"""
    __tablename__ = "nfe"

    id_nfe = Column(Integer, primary_key=True, index=True)
    id_venda = Column(Integer, ForeignKey("vendas.id_venda"), nullable=True, unique=True, index=True)
    numero_nfe = Column(String(50), unique=True, nullable=False, index=True)
    serie_nfe = Column(String(10), nullable=True)
    chave_acesso = Column(String(50), unique=True, nullable=True, index=True)
    status_nfe = Column(String(20), default="RASCUNHO", index=True)
    xml_nfe = Column(LONGBLOB, nullable=True)
    pdf_nfe = Column(LONGBLOB, nullable=True)
    protocolo_autorizacao = Column(String(50), nullable=True)
    data_emissao = Column(DateTime, default=datetime.utcnow)
    data_saida = Column(DateTime, nullable=True)
    natureza_operacao = Column(String(100), nullable=True)
    observacoes = Column(Text, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = relationship("Venda", back_populates="nfe")


class CTE(Base):
    """Modelo de Conhecimento de Transporte Eletrônico"""
    __tablename__ = "cte"

    id_cte = Column(Integer, primary_key=True, index=True)
    numero_cte = Column(String(50), unique=True, nullable=False, index=True)
    serie_cte = Column(String(10), nullable=True)
    chave_acesso = Column(String(50), unique=True, nullable=True, index=True)
    id_venda = Column(Integer, ForeignKey("vendas.id_venda"), nullable=True, index=True)
    data_emissao = Column(DateTime, default=datetime.utcnow)
    status_cte = Column(String(20), default="RASCUNHO", index=True)
    valor_frete = Column(Numeric(15, 2), nullable=False)
    valor_cte = Column(Numeric(15, 2), nullable=False)
    peso_total = Column(Numeric(10, 3), nullable=True)
    volume_total = Column(Integer, nullable=True)
    descricao_carga = Column(Text, nullable=True)
    xml_cte = Column(LONGBLOB, nullable=True)
    protocolo_autorizacao = Column(String(50), nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = relationship("Venda", back_populates="cte")


class NFSe(Base):
    """Modelo de Nota Fiscal de Serviço Eletrônica"""
    __tablename__ = "nfse"

    id_nfse = Column(Integer, primary_key=True, index=True)
    numero_nfse = Column(String(50), unique=True, nullable=False, index=True)
    serie_nfse = Column(String(10), nullable=True)
    rps_numero = Column(String(50), nullable=True)
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"), nullable=False, index=True)
    data_emissao = Column(DateTime, default=datetime.utcnow)
    status_nfse = Column(String(20), default="RASCUNHO", index=True)
    valor_servico = Column(Numeric(15, 2), nullable=False)
    desconto = Column(Numeric(15, 2), default=0.00)
    impostos = Column(Numeric(15, 2), default=0.00)
    valor_liquido = Column(Numeric(15, 2), nullable=False)
    descricao_servico = Column(Text, nullable=True)
    xml_nfse = Column(LONGBLOB, nullable=True)
    pdf_nfse = Column(LONGBLOB, nullable=True)
    url_consulta = Column(String(255), nullable=True)
    protocolo_autorizacao = Column(String(50), nullable=True)
    observacoes = Column(Text, nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class MDFe(Base):
    """Modelo de Manifesto Eletrônico de Documento Fiscal"""
    __tablename__ = "mdfe"

    id_mdfe = Column(Integer, primary_key=True, index=True)
    numero_mdfe = Column(String(50), unique=True, nullable=False, index=True)
    serie_mdfe = Column(String(10), nullable=True)
    chave_acesso = Column(String(50), unique=True, nullable=True, index=True)
    data_emissao = Column(DateTime, default=datetime.utcnow)
    status_mdfe = Column(String(20), default="RASCUNHO", index=True)
    valor_total = Column(Numeric(15, 2), nullable=False)
    quantidade_ctes = Column(Integer, default=0)
    xml_mdfe = Column(LONGBLOB, nullable=True)
    protocolo_autorizacao = Column(String(50), nullable=True)
    data_atualizacao = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
