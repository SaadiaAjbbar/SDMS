from app.modules.clients.repository import ClientRepository
from app.modules.clients.schema import ClientCreate, ClientUpdate
from app.modules.clients._mapper import (
    client_create_to_model,
    client_model_to_response
)
import logging

logger = logging.getLogger(__name__)

class ClientNotFoundError(Exception):
    pass


class ServiceClient:

    def __init__(self, repository: ClientRepository):
        self.repository = repository

    def create(self, data: ClientCreate):
        try:
            client = client_create_to_model(data)
            self.repository.add(client)
            self.repository.commit()
            logger.info(
                "Client %s created successfully",
                client.id
            )
            return client_model_to_response(client)
        except Exception:
            self.repository.rollback()
            raise

    def get_all(self):
        clients = self.repository.get_all()
        return [client_model_to_response(c) for c in clients]

    def get_by_id(self, client_id: int):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundError()

        return client_model_to_response(client)

    def update(self, client_id: int, data: ClientUpdate):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundError()

        try:
            client.nom = data.nom
            client.prenom = data.prenom
            client.email = data.email
            client.telephone = data.telephone
            client.adresse = data.adresse

            self.repository.update(client)
            self.repository.commit()
            logger.info(
                "Client %s updated successfully",
                client.id
            )

            return client_model_to_response(client)

        except Exception:
            self.repository.rollback()
            raise

    def delete(self, client_id: int):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundError()

        try:
            self.repository.delete(client)
            self.repository.commit()
            logger.info(
                "Client %s deleted successfully",
                client_id
            )
        except Exception:
            self.repository.rollback()
            raise