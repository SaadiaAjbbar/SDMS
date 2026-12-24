from app.modules.clients.model import ClientExpediteur
from app.modules.clients.schema import ClientCreate, ClientResponse


def client_create_to_model(data: ClientCreate) -> ClientExpediteur:
    return ClientExpediteur(**data.model_dump())


def client_model_to_response(client: ClientExpediteur) -> ClientResponse:
    return ClientResponse.model_validate(client)