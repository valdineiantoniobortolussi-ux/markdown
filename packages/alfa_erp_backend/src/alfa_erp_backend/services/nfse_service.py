"""
Serviço placeholder para NFS-e.
"""

from sqlalchemy.orm import Session

from ..models.nfse import NFSe


class NFSeService:
    @staticmethod
    def criar_nfse(db: Session, nfse_data) -> NFSe:
        nova = NFSe(**nfse_data.dict())
        db.add(nova)
        db.commit()
        db.refresh(nova)
        return nova

    @staticmethod
    def obter_nfse(db: Session, nfse_id: int) -> NFSe:
        return db.query(NFSe).filter(NFSe.id == nfse_id).first()
