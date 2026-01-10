"""
Serviço placeholder para Inventário.
"""

from sqlalchemy.orm import Session

from ..models.inventario import Inventario


class InventarioService:
    @staticmethod
    def listar_inventario(db: Session, skip: int = 0, limit: int = 10):
        return db.query(Inventario).offset(skip).limit(limit).all()

    @staticmethod
    def obter_inventario(db: Session, item_id: int):
        return db.query(Inventario).filter(Inventario.id == item_id).first()
