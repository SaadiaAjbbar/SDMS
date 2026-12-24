from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schema import (
    DestinataireCreate,
    DestinataireUpdate
)
from app.modules.destinataires._mapper import (
    destinataire_create_to_model,
    destinataire_model_to_response
)
import logging

logger = logging.getLogger(__name__)

class DestinataireNotFoundError(Exception):
    pass


class ServiceDestinataire:

    def __init__(self, repository: DestinataireRepository):
        self.repository = repository

    def create(self, data: DestinataireCreate):
        try:
            destinataire = destinataire_create_to_model(data)
            self.repository.add(destinataire)
            self.repository.commit()
            logger.info(
                "Destinataire %s created successfully",
                destinataire.id
            )
            return destinataire_model_to_response(destinataire)
        except Exception:
            self.repository.rollback()
            raise

    def get_all(self):
        destinataires = self.repository.get_all()
        return [
            destinataire_model_to_response(d)
            for d in destinataires
        ]

    def get_by_id(self, destinataire_id: int):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundError()

        return destinataire_model_to_response(destinataire)

    def update(self, destinataire_id: int, data: DestinataireUpdate):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundError()

        try:
            destinataire.nom = data.nom
            destinataire.prenom = data.prenom
            destinataire.email = data.email
            destinataire.telephone = data.telephone
            destinataire.adresse = data.adresse

            self.repository.update(destinataire)
            self.repository.commit()

            return destinataire_model_to_response(destinataire)

        except Exception:
            self.repository.rollback()
            raise

    def delete(self, destinataire_id: int):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundError()

        try:
            self.repository.delete(destinataire)
            self.repository.commit()
        except Exception:
            self.repository.rollback()
            raise