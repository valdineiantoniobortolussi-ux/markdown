"""
Serviço placeholder para NFe.
"""

from sqlalchemy.orm import Session

from ..models.nfe import NFe


class NFeService:
    @staticmethod
    def criar_nfe(db: Session, nfe_data) -> NFe:
        nova = NFe(**nfe_data.dict())
        db.add(nova)
        db.commit()
        db.refresh(nova)
        return nova

    @staticmethod
    def obter_nfe(db: Session, nfe_id: int) -> NFe:
        return db.query(NFe).filter(NFe.id == nfe_id).first()
