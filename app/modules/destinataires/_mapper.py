from app.modules.destinataires.model import Destinataire
from app.modules.destinataires.schema import (
    DestinataireCreate,
    DestinataireResponse
)


def destinataire_create_to_model(
    data: DestinataireCreate
) -> Destinataire:
    return Destinataire(**data.model_dump())


def destinataire_model_to_response(
    destinataire: Destinataire
) -> DestinataireResponse:
    return DestinataireResponse.model_validate(destinataire)