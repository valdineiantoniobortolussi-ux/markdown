"""
Modelo Cliente para Alfa ERP Flask
"""
from datetime import datetime

from alfa_erp_flask.database import db


class Cliente(db.Model):
    """Modelo de Cliente no ERP"""
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False, index=True)
    nome = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    telefone = db.Column(db.String(20), nullable=True)
    tipo = db.Column(db.String(20), nullable=True)  # PJ, PF
    cpf_cnpj = db.Column(db.String(20), unique=True, nullable=False)
    inscricao_estadual = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.String(255), nullable=False)
    numero = db.Column(db.String(10), nullable=False)
    complemento = db.Column(db.String(255), nullable=True)
    bairro = db.Column(db.String(100), nullable=False)
    cidade = db.Column(db.String(100), nullable=False)
    estado = db.Column(db.String(2), nullable=False)
    cep = db.Column(db.String(10), nullable=False)
    limite_credito = db.Column(db.Float, nullable=True, default=0.0)
    dias_pagamento = db.Column(db.Integer, nullable=True, default=30)
    vendedor_id = db.Column(db.Integer, nullable=True)
    ativo = db.Column(db.Boolean, nullable=False, default=True)
    credito_disponivel = db.Column(db.Float, nullable=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        """Converter modelo para dicionário (JSON-serializable)"""
        return {
            "id": self.id,
            "codigo": self.codigo,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "tipo": self.tipo,
            "cpf_cnpj": self.cpf_cnpj,
            "inscricao_estadual": self.inscricao_estadual,
            "endereco": self.endereco,
            "numero": self.numero,
            "complemento": self.complemento,
            "bairro": self.bairro,
            "cidade": self.cidade,
            "estado": self.estado,
            "cep": self.cep,
            "limite_credito": self.limite_credito,
            "dias_pagamento": self.dias_pagamento,
            "vendedor_id": self.vendedor_id,
            "ativo": self.ativo,
            "credito_disponivel": self.credito_disponivel,
            "criado_em": self.criado_em.isoformat() if self.criado_em else None,
            "atualizado_em": self.atualizado_em.isoformat() if self.atualizado_em else None,
        }
