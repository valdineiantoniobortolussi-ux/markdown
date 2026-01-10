"""
Modelos ERP para Alfa ERP Flask - COMPLETO
Todas as tabelas principais do ERP
"""
from datetime import datetime
from decimal import Decimal

from alfa_erp_flask.database import db


class Categoria(db.Model):
    """Modelo de Categoria de Produtos"""
    __tablename__ = "categorias"

    id_categoria = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(200), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    produtos = db.relationship("Produto", back_populates="categoria", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id_categoria": self.id_categoria,
            "codigo": self.codigo,
            "nome": self.nome,
            "descricao": self.descricao,
            "ativo": self.ativo,
            "data_cadastro": self.data_cadastro.isoformat() if self.data_cadastro else None,
            "data_atualizacao": self.data_atualizacao.isoformat() if self.data_atualizacao else None,
        }


class Produto(db.Model):
    """Modelo de Produto"""
    __tablename__ = "produtos"

    id_produto = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(300), nullable=False, index=True)
    descricao = db.Column(db.Text, nullable=True)
    id_categoria = db.Column(db.Integer, db.ForeignKey("categorias.id_categoria"), nullable=False, index=True)
    preco_custo = db.Column(db.Numeric(15, 2), nullable=False)
    preco_venda = db.Column(db.Numeric(15, 2), nullable=False)
    margem_lucro = db.Column(db.Numeric(5, 2), nullable=True)
    estoque_minimo = db.Column(db.Integer, default=10)
    estoque_maximo = db.Column(db.Integer, default=1000)
    unidade_medida = db.Column(db.String(20), default="UN")
    sku = db.Column(db.String(100), index=True, nullable=True)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    categoria = db.relationship("Categoria", back_populates="produtos")
    estoque = db.relationship("Estoque", back_populates="produto", uselist=False, cascade="all, delete-orphan")
    itens_venda = db.relationship("ItemVenda", back_populates="produto", cascade="all, delete-orphan")
    itens_compra = db.relationship("ItemCompra", back_populates="produto", cascade="all, delete-orphan")
    movimentacoes = db.relationship("MovimentacaoEstoque", back_populates="produto", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id_produto": self.id_produto,
            "codigo": self.codigo,
            "nome": self.nome,
            "descricao": self.descricao,
            "id_categoria": self.id_categoria,
            "preco_custo": float(self.preco_custo) if self.preco_custo else 0,
            "preco_venda": float(self.preco_venda) if self.preco_venda else 0,
            "margem_lucro": float(self.margem_lucro) if self.margem_lucro else 0,
            "estoque_minimo": self.estoque_minimo,
            "estoque_maximo": self.estoque_maximo,
            "unidade_medida": self.unidade_medida,
            "sku": self.sku,
            "ativo": self.ativo,
            "data_cadastro": self.data_cadastro.isoformat() if self.data_cadastro else None,
        }


class Estoque(db.Model):
    """Modelo de Estoque"""
    __tablename__ = "estoque"

    id_estoque = db.Column(db.Integer, primary_key=True, index=True)
    id_produto = db.Column(db.Integer, db.ForeignKey("produtos.id_produto"), nullable=False, unique=True, index=True)
    quantidade_atual = db.Column(db.Integer, default=0)
    quantidade_reservada = db.Column(db.Integer, default=0)
    quantidade_disponivel = db.Column(db.Integer, nullable=True)
    localizacao = db.Column(db.String(100), nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    produto = db.relationship("Produto", back_populates="estoque")

    def to_dict(self):
        return {
            "id_estoque": self.id_estoque,
            "id_produto": self.id_produto,
            "quantidade_atual": self.quantidade_atual,
            "quantidade_reservada": self.quantidade_reservada,
            "quantidade_disponivel": self.quantidade_atual - self.quantidade_reservada,
            "localizacao": self.localizacao,
        }


class MovimentacaoEstoque(db.Model):
    """Modelo de Movimentação de Estoque"""
    __tablename__ = "movimentacao_estoque"

    id_movimentacao = db.Column(db.Integer, primary_key=True, index=True)
    id_produto = db.Column(db.Integer, db.ForeignKey("produtos.id_produto"), nullable=False, index=True)
    tipo_movimento = db.Column(db.String(50), nullable=False, index=True)  # ENTRADA, SAIDA, AJUSTE, DEVOLUCAO
    quantidade = db.Column(db.Integer, nullable=False)
    motivo = db.Column(db.String(255), nullable=True)
    documento_referencia = db.Column(db.String(50), nullable=True)
    usuario_responsavel = db.Column(db.String(100), nullable=True)
    data_movimento = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    # Relacionamentos
    produto = db.relationship("Produto", back_populates="movimentacoes")

    def to_dict(self):
        return {
            "id_movimentacao": self.id_movimentacao,
            "id_produto": self.id_produto,
            "tipo_movimento": self.tipo_movimento,
            "quantidade": self.quantidade,
            "motivo": self.motivo,
            "documento_referencia": self.documento_referencia,
            "usuario_responsavel": self.usuario_responsavel,
            "data_movimento": self.data_movimento.isoformat() if self.data_movimento else None,
        }


class Vendedor(db.Model):
    """Modelo de Vendedor"""
    __tablename__ = "vendedores"

    id_vendedor = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(150), index=True, nullable=True)
    telefone = db.Column(db.String(20), nullable=True)
    cpf = db.Column(db.String(14), unique=True, nullable=True)
    comissao_percentual = db.Column(db.Numeric(5, 2), default=5.00)
    meta_mensal = db.Column(db.Numeric(15, 2), default=0.00)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    vendas = db.relationship("Venda", back_populates="vendedor", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id_vendedor": self.id_vendedor,
            "codigo": self.codigo,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "cpf": self.cpf,
            "comissao_percentual": float(self.comissao_percentual) if self.comissao_percentual else 0,
            "meta_mensal": float(self.meta_mensal) if self.meta_mensal else 0,
            "ativo": self.ativo,
        }


class Cliente(db.Model):
    """Modelo de Cliente"""
    __tablename__ = "clientes"

    id_cliente = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(200), nullable=False)
    razao_social = db.Column(db.String(300), nullable=True)
    tipo_pessoa = db.Column(db.String(2), default="PJ")  # PF ou PJ
    cnpj = db.Column(db.String(18), unique=True, nullable=True, index=True)
    cpf = db.Column(db.String(14), unique=True, nullable=True, index=True)
    inscricao_estadual = db.Column(db.String(30), nullable=True)
    email = db.Column(db.String(150), nullable=True, index=True)
    telefone = db.Column(db.String(20), nullable=True)
    celular = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.String(300), nullable=True)
    numero = db.Column(db.String(20), nullable=True)
    complemento = db.Column(db.String(150), nullable=True)
    bairro = db.Column(db.String(100), nullable=True)
    cidade = db.Column(db.String(100), nullable=True, index=True)
    estado = db.Column(db.String(2), nullable=True)
    cep = db.Column(db.String(10), nullable=True)
    limite_credito = db.Column(db.Numeric(15, 2), default=0.00)
    credito_utilizado = db.Column(db.Numeric(15, 2), default=0.00)
    credito_disponivel = db.Column(db.Numeric(15, 2), nullable=True)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    vendas = db.relationship("Venda", back_populates="cliente", cascade="all, delete-orphan")
    recebimentos = db.relationship("Recebimento", back_populates="venda")

    def to_dict(self):
        return {
            "id_cliente": self.id_cliente,
            "codigo": self.codigo,
            "nome": self.nome,
            "razao_social": self.razao_social,
            "tipo_pessoa": self.tipo_pessoa,
            "cnpj": self.cnpj,
            "cpf": self.cpf,
            "email": self.email,
            "telefone": self.telefone,
            "celular": self.celular,
            "endereco": self.endereco,
            "cidade": self.cidade,
            "estado": self.estado,
            "cep": self.cep,
            "limite_credito": float(self.limite_credito) if self.limite_credito else 0,
            "credito_utilizado": float(self.credito_utilizado) if self.credito_utilizado else 0,
            "credito_disponivel": float(self.limite_credito) - float(self.credito_utilizado) if self.limite_credito and self.credito_utilizado else 0,
            "ativo": self.ativo,
        }


class Venda(db.Model):
    """Modelo de Venda"""
    __tablename__ = "vendas"

    id_venda = db.Column(db.Integer, primary_key=True, index=True)
    numero_venda = db.Column(db.String(50), unique=True, nullable=False, index=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey("clientes.id_cliente"), nullable=False, index=True)
    id_vendedor = db.Column(db.Integer, db.ForeignKey("vendedores.id_vendedor"), nullable=False, index=True)
    data_venda = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    status_venda = db.Column(db.String(20), default="CONFIRMADA", index=True)  # RASCUNHO, CONFIRMADA, CANCELADA, DEVOLVIDA
    subtotal = db.Column(db.Numeric(15, 2), nullable=False)
    desconto = db.Column(db.Numeric(15, 2), default=0.00)
    total_venda = db.Column(db.Numeric(15, 2), nullable=False)
    valor_comissao = db.Column(db.Numeric(15, 2), nullable=True)
    observacoes = db.Column(db.Text, nullable=True)
    data_entrega = db.Column(db.Date, nullable=True)
    data_cancelamento = db.Column(db.DateTime, nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    cliente = db.relationship("Cliente", back_populates="vendas")
    vendedor = db.relationship("Vendedor", back_populates="vendas")
    itens = db.relationship("ItemVenda", back_populates="venda", cascade="all, delete-orphan")
    recebimentos = db.relationship("Recebimento", back_populates="venda", cascade="all, delete-orphan")
    nfe = db.relationship("NFe", back_populates="venda", uselist=False, cascade="all, delete-orphan")
    cte = db.relationship("CTE", back_populates="venda", cascade="all, delete-orphan")

    def to_dict(self, incluir_itens=True):
        return {
            "id_venda": self.id_venda,
            "numero_venda": self.numero_venda,
            "id_cliente": self.id_cliente,
            "id_vendedor": self.id_vendedor,
            "data_venda": self.data_venda.isoformat() if self.data_venda else None,
            "status_venda": self.status_venda,
            "subtotal": float(self.subtotal) if self.subtotal else 0,
            "desconto": float(self.desconto) if self.desconto else 0,
            "total_venda": float(self.total_venda) if self.total_venda else 0,
            "valor_comissao": float(self.valor_comissao) if self.valor_comissao else 0,
            "observacoes": self.observacoes,
            "itens": [item.to_dict() for item in self.itens] if incluir_itens else None,
        }


class ItemVenda(db.Model):
    """Modelo de Item de Venda"""
    __tablename__ = "itens_venda"

    id_item_venda = db.Column(db.Integer, primary_key=True, index=True)
    id_venda = db.Column(db.Integer, db.ForeignKey("vendas.id_venda"), nullable=False, index=True)
    id_produto = db.Column(db.Integer, db.ForeignKey("produtos.id_produto"), nullable=False, index=True)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Numeric(15, 2), nullable=False)
    desconto_item = db.Column(db.Numeric(15, 2), default=0.00)
    subtotal = db.Column(db.Numeric(15, 2), nullable=True)
    numero_serie = db.Column(db.String(100), nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = db.relationship("Venda", back_populates="itens")
    produto = db.relationship("Produto", back_populates="itens_venda")

    def to_dict(self):
        return {
            "id_item_venda": self.id_item_venda,
            "id_venda": self.id_venda,
            "id_produto": self.id_produto,
            "quantidade": self.quantidade,
            "preco_unitario": float(self.preco_unitario) if self.preco_unitario else 0,
            "desconto_item": float(self.desconto_item) if self.desconto_item else 0,
            "subtotal": float(self.subtotal) if self.subtotal else (self.quantidade * float(self.preco_unitario) - float(self.desconto_item)),
        }


class Fornecedor(db.Model):
    """Modelo de Fornecedor"""
    __tablename__ = "fornecedores"

    id_fornecedor = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(50), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(200), nullable=False)
    razao_social = db.Column(db.String(300), nullable=True)
    cnpj = db.Column(db.String(18), unique=True, nullable=True, index=True)
    email = db.Column(db.String(150), nullable=True)
    telefone = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.String(300), nullable=True)
    numero = db.Column(db.String(20), nullable=True)
    bairro = db.Column(db.String(100), nullable=True)
    cidade = db.Column(db.String(100), nullable=True)
    estado = db.Column(db.String(2), nullable=True)
    cep = db.Column(db.String(10), nullable=True)
    ativo = db.Column(db.Boolean, default=True, index=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    compras = db.relationship("Compra", back_populates="fornecedor", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id_fornecedor": self.id_fornecedor,
            "codigo": self.codigo,
            "nome": self.nome,
            "razao_social": self.razao_social,
            "cnpj": self.cnpj,
            "email": self.email,
            "telefone": self.telefone,
            "endereco": self.endereco,
            "cidade": self.cidade,
            "estado": self.estado,
            "ativo": self.ativo,
        }


class Compra(db.Model):
    """Modelo de Compra"""
    __tablename__ = "compras"

    id_compra = db.Column(db.Integer, primary_key=True, index=True)
    numero_compra = db.Column(db.String(50), unique=True, nullable=False, index=True)
    id_fornecedor = db.Column(db.Integer, db.ForeignKey("fornecedores.id_fornecedor"), nullable=False, index=True)
    data_compra = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    status_compra = db.Column(db.String(20), default="CONFIRMADA", index=True)  # RASCUNHO, CONFIRMADA, CANCELADA, RECEBIDA
    subtotal = db.Column(db.Numeric(15, 2), nullable=False)
    impostos = db.Column(db.Numeric(15, 2), default=0.00)
    frete = db.Column(db.Numeric(15, 2), default=0.00)
    desconto = db.Column(db.Numeric(15, 2), default=0.00)
    total_compra = db.Column(db.Numeric(15, 2), nullable=False)
    observacoes = db.Column(db.Text, nullable=True)
    data_entrega = db.Column(db.Date, nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    fornecedor = db.relationship("Fornecedor", back_populates="compras")
    itens = db.relationship("ItemCompra", back_populates="compra", cascade="all, delete-orphan")
    pagamentos = db.relationship("Pagamento", back_populates="compra", cascade="all, delete-orphan")

    def to_dict(self, incluir_itens=True):
        return {
            "id_compra": self.id_compra,
            "numero_compra": self.numero_compra,
            "id_fornecedor": self.id_fornecedor,
            "data_compra": self.data_compra.isoformat() if self.data_compra else None,
            "status_compra": self.status_compra,
            "subtotal": float(self.subtotal) if self.subtotal else 0,
            "impostos": float(self.impostos) if self.impostos else 0,
            "frete": float(self.frete) if self.frete else 0,
            "desconto": float(self.desconto) if self.desconto else 0,
            "total_compra": float(self.total_compra) if self.total_compra else 0,
            "itens": [item.to_dict() for item in self.itens] if incluir_itens else None,
        }


class ItemCompra(db.Model):
    """Modelo de Item de Compra"""
    __tablename__ = "itens_compra"

    id_item_compra = db.Column(db.Integer, primary_key=True, index=True)
    id_compra = db.Column(db.Integer, db.ForeignKey("compras.id_compra"), nullable=False, index=True)
    id_produto = db.Column(db.Integer, db.ForeignKey("produtos.id_produto"), nullable=False, index=True)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Numeric(15, 2), nullable=False)
    desconto_item = db.Column(db.Numeric(15, 2), default=0.00)
    subtotal = db.Column(db.Numeric(15, 2), nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    compra = db.relationship("Compra", back_populates="itens")
    produto = db.relationship("Produto", back_populates="itens_compra")

    def to_dict(self):
        return {
            "id_item_compra": self.id_item_compra,
            "id_compra": self.id_compra,
            "id_produto": self.id_produto,
            "quantidade": self.quantidade,
            "preco_unitario": float(self.preco_unitario) if self.preco_unitario else 0,
            "desconto_item": float(self.desconto_item) if self.desconto_item else 0,
            "subtotal": float(self.subtotal) if self.subtotal else (self.quantidade * float(self.preco_unitario) - float(self.desconto_item)),
        }


class Recebimento(db.Model):
    """Modelo de Recebimento (Pagamento de Venda)"""
    __tablename__ = "recebimentos"

    id_recebimento = db.Column(db.Integer, primary_key=True, index=True)
    id_venda = db.Column(db.Integer, db.ForeignKey("vendas.id_venda"), nullable=False, index=True)
    numero_recebimento = db.Column(db.String(50), unique=True, nullable=False, index=True)
    valor_recebido = db.Column(db.Numeric(15, 2), nullable=False)
    data_recebimento = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    tipo_pagamento = db.Column(db.String(50), nullable=False, index=True)  # DINHEIRO, CARTAO_CREDITO, etc
    numero_documento = db.Column(db.String(100), nullable=True)
    desconto_concedido = db.Column(db.Numeric(15, 2), default=0.00)
    juros_cobrado = db.Column(db.Numeric(15, 2), default=0.00)
    observacoes = db.Column(db.Text, nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = db.relationship("Venda", back_populates="recebimentos")

    def to_dict(self):
        return {
            "id_recebimento": self.id_recebimento,
            "id_venda": self.id_venda,
            "numero_recebimento": self.numero_recebimento,
            "valor_recebido": float(self.valor_recebido) if self.valor_recebido else 0,
            "data_recebimento": self.data_recebimento.isoformat() if self.data_recebimento else None,
            "tipo_pagamento": self.tipo_pagamento,
            "numero_documento": self.numero_documento,
        }


class Pagamento(db.Model):
    """Modelo de Pagamento (Pagamento de Compra)"""
    __tablename__ = "pagamentos"

    id_pagamento = db.Column(db.Integer, primary_key=True, index=True)
    id_compra = db.Column(db.Integer, db.ForeignKey("compras.id_compra"), nullable=False, index=True)
    numero_pagamento = db.Column(db.String(50), unique=True, nullable=False, index=True)
    valor_pago = db.Column(db.Numeric(15, 2), nullable=False)
    data_pagamento = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    tipo_pagamento = db.Column(db.String(50), nullable=False, index=True)
    numero_documento = db.Column(db.String(100), nullable=True)
    desconto_obtido = db.Column(db.Numeric(15, 2), default=0.00)
    juros_pago = db.Column(db.Numeric(15, 2), default=0.00)
    observacoes = db.Column(db.Text, nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    compra = db.relationship("Compra", back_populates="pagamentos")

    def to_dict(self):
        return {
            "id_pagamento": self.id_pagamento,
            "id_compra": self.id_compra,
            "numero_pagamento": self.numero_pagamento,
            "valor_pago": float(self.valor_pago) if self.valor_pago else 0,
            "data_pagamento": self.data_pagamento.isoformat() if self.data_pagamento else None,
            "tipo_pagamento": self.tipo_pagamento,
        }


class NFe(db.Model):
    """Modelo de Nota Fiscal Eletrônica"""
    __tablename__ = "nfe"

    id_nfe = db.Column(db.Integer, primary_key=True, index=True)
    id_venda = db.Column(db.Integer, db.ForeignKey("vendas.id_venda"), nullable=True, unique=True, index=True)
    numero_nfe = db.Column(db.String(50), unique=True, nullable=False, index=True)
    serie_nfe = db.Column(db.String(10), nullable=True)
    chave_acesso = db.Column(db.String(50), unique=True, nullable=True, index=True)
    status_nfe = db.Column(db.String(20), default="RASCUNHO", index=True)
    xml_nfe = db.Column(db.LargeBinary, nullable=True)
    pdf_nfe = db.Column(db.LargeBinary, nullable=True)
    protocolo_autorizacao = db.Column(db.String(50), nullable=True)
    data_emissao = db.Column(db.DateTime, default=datetime.utcnow)
    data_saida = db.Column(db.DateTime, nullable=True)
    natureza_operacao = db.Column(db.String(100), nullable=True)
    observacoes = db.Column(db.Text, nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = db.relationship("Venda", back_populates="nfe")

    def to_dict(self):
        return {
            "id_nfe": self.id_nfe,
            "id_venda": self.id_venda,
            "numero_nfe": self.numero_nfe,
            "serie_nfe": self.serie_nfe,
            "chave_acesso": self.chave_acesso,
            "status_nfe": self.status_nfe,
            "protocolo_autorizacao": self.protocolo_autorizacao,
            "data_emissao": self.data_emissao.isoformat() if self.data_emissao else None,
        }


class CTE(db.Model):
    """Modelo de Conhecimento de Transporte Eletrônico"""
    __tablename__ = "cte"

    id_cte = db.Column(db.Integer, primary_key=True, index=True)
    numero_cte = db.Column(db.String(50), unique=True, nullable=False, index=True)
    serie_cte = db.Column(db.String(10), nullable=True)
    chave_acesso = db.Column(db.String(50), unique=True, nullable=True, index=True)
    id_venda = db.Column(db.Integer, db.ForeignKey("vendas.id_venda"), nullable=True, index=True)
    data_emissao = db.Column(db.DateTime, default=datetime.utcnow)
    status_cte = db.Column(db.String(20), default="RASCUNHO", index=True)
    valor_frete = db.Column(db.Numeric(15, 2), nullable=False)
    valor_cte = db.Column(db.Numeric(15, 2), nullable=False)
    peso_total = db.Column(db.Numeric(10, 3), nullable=True)
    volume_total = db.Column(db.Integer, nullable=True)
    descricao_carga = db.Column(db.Text, nullable=True)
    xml_cte = db.Column(db.LargeBinary, nullable=True)
    protocolo_autorizacao = db.Column(db.String(50), nullable=True)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relacionamentos
    venda = db.relationship("Venda", back_populates="cte")

    def to_dict(self):
        return {
            "id_cte": self.id_cte,
            "numero_cte": self.numero_cte,
            "chave_acesso": self.chave_acesso,
            "status_cte": self.status_cte,
            "valor_frete": float(self.valor_frete) if self.valor_frete else 0,
            "valor_cte": float(self.valor_cte) if self.valor_cte else 0,
        }
