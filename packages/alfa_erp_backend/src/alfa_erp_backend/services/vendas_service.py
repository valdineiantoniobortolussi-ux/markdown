"""
Serviço placeholder para Vendas.
"""

from typing import List

from sqlalchemy.orm import Session

from ..models.vendas import Venda


class VendaService:
    @staticmethod
    def criar_venda(db: Session, venda_data) -> Venda:
        nova = Venda(**venda_data.dict())
        db.add(nova)
        db.commit()
        db.refresh(nova)
        return nova

    @staticmethod
    def obter_venda(db: Session, venda_id: int) -> Venda:
        return db.query(Venda).filter(Venda.id == venda_id).first()

    @staticmethod
    def listar_vendas(db: Session, skip: int = 0, limit: int = 10) -> List[Venda]:
        return db.query(Venda).offset(skip).limit(limit).all()
