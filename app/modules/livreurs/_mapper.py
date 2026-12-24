from app.modules.livreurs.model import Livreur
from app.modules.livreurs.schema import LivreurCreate, LivreurResponse


def livreur_create_to_model(data: LivreurCreate) -> Livreur:
    return Livreur(**data.model_dump())


def livreur_model_to_response(livreur: Livreur) -> LivreurResponse:
    return LivreurResponse.model_validate(livreur)