from app.modules.historique.repository import HistoriqueRepository


class ServiceHistorique:

    def __init__(self, repository: HistoriqueRepository):
        self.repository = repository

    def get_all(self):

        historiques = self.repository.get_all()

        from app.modules.historique._mapper import (
            historique_model_to_response
        )

        return [
            historique_model_to_response(h)
            for h in historiques
        ]

    def get_by_colis_id(self, colis_id: int):

        historiques = self.repository.get_by_colis_id(colis_id)

        from app.modules.historique._mapper import (
            historique_model_to_response
        )

        return [
            historique_model_to_response(h)
            for h in historiques
        ]