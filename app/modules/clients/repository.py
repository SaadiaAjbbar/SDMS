from sqlalchemy.orm import Session
from app.modules.clients.model import ClientExpediteur


class ClientRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(self, client: ClientExpediteur):
        self.session.add(client)
        self.session.flush()
        return client

    def get_all(self):
        return self.session.query(ClientExpediteur).all()

    def get_by_id(self, client_id: int):
        return self.session.query(ClientExpediteur).filter(
            ClientExpediteur.id == client_id
        ).first()

    def update(self, client: ClientExpediteur):
        self.session.flush()
        return client

    def delete(self, client: ClientExpediteur):
        self.session.delete(client)

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()