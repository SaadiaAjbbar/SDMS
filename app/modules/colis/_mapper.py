from app.modules.colis.model import Colis
from app.modules.colis.schema import ColisCreate, ColisResponse


def colis_create_to_model(data: ColisCreate) -> Colis:
    return Colis(
        **data.model_dump(),
    )


def colis_model_to_response(colis: Colis) -> ColisResponse:
    return ColisResponse.model_validate(colis)