from app.modules.historique.model import HistoriqueLivraison
from app.modules.historique.schema import HistoriqueResponse


def historique_model_to_response(
    historique: HistoriqueLivraison
) -> HistoriqueResponse:

    return HistoriqueResponse.model_validate(historique)