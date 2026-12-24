from sqlalchemy.orm import Session
from app.modules.destinataires.model import Destinataire


class DestinataireRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(self, destinataire: Destinataire):
        self.session.add(destinataire)
        self.session.flush()
        return destinataire

    def get_all(self):
        return self.session.query(Destinataire).all()

    def get_by_id(self, destinataire_id: int):
        return self.session.query(Destinataire).filter(
            Destinataire.id == destinataire_id
        ).first()

    def update(self, destinataire: Destinataire):
        self.session.flush()
        return destinataire

    def delete(self, destinataire: Destinataire):
        self.session.delete(destinataire)

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()