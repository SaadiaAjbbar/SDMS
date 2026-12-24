from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.clients.schema import ClientCreate, ClientUpdate, ClientResponse
from app.modules.clients.service import ServiceClient, ClientNotFoundError
from app.core.dependencies import get_client_service


router = APIRouter(prefix="/clients", tags=["Clients"])


@router.post("/", response_model=ClientResponse, status_code=201)
def create_client(
    data: ClientCreate,
    service: ServiceClient = Depends(get_client_service)
):
    return service.create(data)


@router.get("/", response_model=list[ClientResponse])
def get_all_clients(
    service: ServiceClient = Depends(get_client_service)
):
    return service.get_all()


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: int,
    service: ServiceClient = Depends(get_client_service)
):
    try:
        return service.get_by_id(client_id)
    except ClientNotFoundError:
        raise HTTPException(404, "Client not found")


@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: int,
    data: ClientUpdate,
    service: ServiceClient = Depends(get_client_service)
):
    try:
        return service.update(client_id, data)
    except ClientNotFoundError:
        raise HTTPException(404, "Client not found")


@router.delete("/{client_id}", status_code=204)
def delete_client(
    client_id: int,
    service: ServiceClient = Depends(get_client_service)
):
    try:
        service.delete(client_id)
    except ClientNotFoundError:
        raise HTTPException(404, "Client not found")