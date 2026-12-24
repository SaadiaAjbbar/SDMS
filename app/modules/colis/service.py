from app.modules.colis.repository import ColisRepository
from app.modules.colis.schema import (
    ColisCreate,
    ColisResponse
)
from app.modules.colis._mapper import (
    colis_create_to_model,
    colis_model_to_response
)

from app.modules.colis.enums import StatutColis

from app.modules.historique.model import HistoriqueLivraison
from app.modules.historique.repository import HistoriqueRepository
import logging

logger = logging.getLogger(__name__)

class ColisNotFoundError(Exception):
    pass


class LivreurNotFoundError(Exception):
    pass


class ServiceColis:

    def __init__(
        self,
        colis_repository: ColisRepository,
        historique_repository: HistoriqueRepository,
        livreur_repository
    ):
        self.colis_repository = colis_repository
        self.historique_repository = historique_repository
        self.livreur_repository = livreur_repository

    # CREATE COLIS
    def create(self, data: ColisCreate) -> ColisResponse:

        try:
            colis = colis_create_to_model(data)

            # Initial status
            colis.statut = StatutColis.CREE

            self.colis_repository.add(colis)

            # Automatic history creation
            historique = HistoriqueLivraison(
                id_colis=colis.id,
                statut=StatutColis.CREE,
                commentaire="Création du colis"
            )

            self.historique_repository.add(historique)

            # One transaction for both records
            self.colis_repository.commit()
            logger.info(
                "Colis %s created successfully",
                colis.id
            )
            return colis_model_to_response(colis)

        except Exception:
            self.colis_repository.rollback()
            raise

    # READ ALL
    def get_all(self) -> list[ColisResponse]:

        colis_list = self.colis_repository.get_all()

        return [
            colis_model_to_response(colis)
            for colis in colis_list
        ]

    # READ BY ID
    def get_by_id(self, colis_id: int) -> ColisResponse:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundError()

        return colis_model_to_response(colis)

    # UPDATE STATUS
    def update_status(
        self,
        colis_id: int,
        nouveau_statut: StatutColis,
        commentaire: str | None = None
    ) -> ColisResponse:

        colis = self.colis_repository.get_by_id(colis_id)
        ancien_statut = colis.statut
        if colis is None:
            raise ColisNotFoundError()

        try:
            # Update current status
            colis.statut = nouveau_statut

            self.colis_repository.update(colis)

            # Add new history
            historique = HistoriqueLivraison(
                id_colis=colis.id,
                statut=nouveau_statut,
                commentaire=commentaire
            )

            self.historique_repository.add(historique)

            self.colis_repository.commit()
            logger.info(
                "Colis %s status changed from %s to %s",
                colis.id,
                ancien_statut.value,
                nouveau_statut.value
            )
            return colis_model_to_response(colis)

        except Exception:
            self.colis_repository.rollback()
            raise

    # ASSIGN LIVREUR
    def assign_livreur(
        self,
        colis_id: int,
        livreur_id: int

    ) -> ColisResponse:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundError()

        livreur = self.livreur_repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundError()
        if livreur.id_zone != colis.id_zone:
            raise ValueError("Le livreur n'appartient pas à la zone du colis")
        try:
            colis.id_livreur = livreur_id

            self.colis_repository.update(colis)
            self.colis_repository.commit()
            logger.info(
                "Colis %s assigned to Livreur %s",
                colis.id,
                livreur_id
            )
            return colis_model_to_response(colis)

        except Exception:
            self.colis_repository.rollback()
            raise

    # DELETE
    def delete(self, colis_id: int) -> None:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundError()

        try:
            self.colis_repository.delete(colis)
            self.colis_repository.commit()
            logger.info(
                "Colis %s deleted successfully",
                colis_id
            )

        except Exception:
            self.colis_repository.rollback()
            raise

    def get_paginated(
        self,
        page: int,
        size: int,
        sort_by: str = "id",
        order: str = "asc"
    ):
        result = self.colis_repository.get_paginated(
            page,
            size,
            sort_by,
            order
        )

        result["items"] = [
            colis_model_to_response(colis)
            for colis in result["items"]
        ]

        return result