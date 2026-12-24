from fastapi import APIRouter, Depends, HTTPException

from app.modules.destinataires.schema import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)
from app.modules.destinataires.service import (
    ServiceDestinataire,
    DestinataireNotFoundError
)
from app.core.dependencies import get_destinataire_service


router = APIRouter(prefix="/destinataires", tags=["Destinataires"])


@router.post("/", response_model=DestinataireResponse, status_code=201)
def create_destinataire(
    data: DestinataireCreate,
    service: ServiceDestinataire = Depends(get_destinataire_service)
):
    return service.create(data)


@router.get("/", response_model=list[DestinataireResponse])
def get_all_destinataires(
    service: ServiceDestinataire = Depends(get_destinataire_service)
):
    return service.get_all()


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(
    destinataire_id: int,
    service: ServiceDestinataire = Depends(get_destinataire_service)
):
    try:
        return service.get_by_id(destinataire_id)
    except DestinataireNotFoundError:
        raise HTTPException(404, "Destinataire not found")


@router.put("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: ServiceDestinataire = Depends(get_destinataire_service)
):
    try:
        return service.update(destinataire_id, data)
    except DestinataireNotFoundError:
        raise HTTPException(404, "Destinataire not found")


@router.delete("/{destinataire_id}", status_code=204)
def delete_destinataire(
    destinataire_id: int,
    service: ServiceDestinataire = Depends(get_destinataire_service)
):
    try:
        service.delete(destinataire_id)
    except DestinataireNotFoundError:
        raise HTTPException(404, "Destinataire not found")