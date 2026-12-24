from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.schema import LivreurCreate, LivreurUpdate
from app.modules.livreurs._mapper import (
    livreur_create_to_model,
    livreur_model_to_response
)
import logging

logger = logging.getLogger(__name__)

class LivreurNotFoundError(Exception):
    pass


class ServiceLivreur:

    def __init__(self, repository: LivreurRepository):
        self.repository = repository

    def create(self, data: LivreurCreate):
        try:
            livreur = livreur_create_to_model(data)
            self.repository.add(livreur)
            self.repository.commit()
            logger.info(
                "Livreur %s created successfully",
                livreur.id
            )
            return livreur_model_to_response(livreur)
        except Exception:
            self.repository.rollback()
            raise

    def get_all(self):
        livreurs = self.repository.get_all()
        return [livreur_model_to_response(l) for l in livreurs]

    def get_by_id(self, livreur_id: int):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundError()

        return livreur_model_to_response(livreur)

    def update(self, livreur_id: int, data: LivreurUpdate):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundError()

        try:
            livreur.nom = data.nom
            livreur.prenom = data.prenom
            livreur.telephone = data.telephone
            livreur.vehicule = data.vehicule
            livreur.id_zone = data.id_zone

            self.repository.update(livreur)
            self.repository.commit()

            return livreur_model_to_response(livreur)

        except Exception:
            self.repository.rollback()
            raise

    def delete(self, livreur_id: int):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundError()

        try:
            self.repository.delete(livreur)
            self.repository.commit()
        except Exception:
            self.repository.rollback()
            raise