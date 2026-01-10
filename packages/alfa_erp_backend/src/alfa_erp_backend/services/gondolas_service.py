"""
Serviço placeholder para Gôndolas.
"""

from sqlalchemy.orm import Session

from ..models.gondolas import Gondola


class GondolasService:
    @staticmethod
    def criar_gondola(db: Session, data) -> Gondola:
        nova = Gondola(**data.dict())
        db.add(nova)
        db.commit()
        db.refresh(nova)
        return nova

    @staticmethod
    def listar_gondolas(db: Session, skip: int = 0, limit: int = 10):
        return db.query(Gondola).offset(skip).limit(limit).all()
