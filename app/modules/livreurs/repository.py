from sqlalchemy.orm import Session
from app.modules.livreurs.model import Livreur


class LivreurRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(self, livreur: Livreur):
        self.session.add(livreur)
        self.session.flush()
        return livreur

    def get_all(self):
        return self.session.query(Livreur).all()

    def get_by_id(self, livreur_id: int):
        return self.session.query(Livreur).filter(
            Livreur.id == livreur_id
        ).first()

    def update(self, livreur: Livreur):
        self.session.flush()
        return livreur

    def delete(self, livreur: Livreur):
        self.session.delete(livreur)

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()