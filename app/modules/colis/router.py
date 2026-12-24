from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.colis.schema import (
    ColisCreate,
    ColisResponse,
    ColisUpdateStatut,
    ColisAssignLivreur
)

from app.modules.colis.service import (
    ServiceColis,
    ColisNotFoundError,
    LivreurNotFoundError
)

from app.core.dependencies import get_colis_service
from fastapi import Query
from app.core.pagination import PaginatedResponse

router = APIRouter(
    prefix="/colis",
    tags=["Colis"]
)


# CREATE
@router.post(
    "/",
    response_model=ColisResponse,
    status_code=status.HTTP_201_CREATED
)
def create_colis(
    data: ColisCreate,
    service: ServiceColis = Depends(get_colis_service)
):
    return service.create(data)


# READ ALL
@router.get("/", response_model=list[ColisResponse])
def get_all_colis(
    service: ServiceColis = Depends(get_colis_service)
):
    return service.get_all()


# READ BY ID
@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(
    colis_id: int,
    service: ServiceColis = Depends(get_colis_service)
):
    try:
        return service.get_by_id(colis_id)

    except ColisNotFoundError:
        raise HTTPException(404, "Colis not found")


# UPDATE STATUS
@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_colis_status(
    colis_id: int,
    data: ColisUpdateStatut,
    service: ServiceColis = Depends(get_colis_service)
):
    try:
        return service.update_status(
            colis_id,
            data.statut,
            data.commentaire
        )

    except ColisNotFoundError:
        raise HTTPException(404, "Colis not found")


# ASSIGN LIVREUR
@router.patch("/{colis_id}/livreur", response_model=ColisResponse)
def assign_livreur(
    colis_id: int,
    data: ColisAssignLivreur,
    service: ServiceColis = Depends(get_colis_service)
):
    try:
        return service.assign_livreur(
            colis_id,
            data.id_livreur
        )

    except ColisNotFoundError:
        raise HTTPException(404, "Colis not found")

    except LivreurNotFoundError:
        raise HTTPException(404, "Livreur not found")
    except ValueError as error:
        raise HTTPException(400, str(error))


# DELETE
@router.delete(
    "/{colis_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_colis(
    colis_id: int,
    service: ServiceColis = Depends(get_colis_service)
):
    try:
        service.delete(colis_id)

    except ColisNotFoundError:
        raise HTTPException(404, "Colis not found")
@router.get("/pagination")
def get_paginated_colis(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort_by: str = Query(default="id"),
    order: str = Query(default="asc"),
    service: ServiceColis = Depends(get_colis_service)
):
    try:
        return service.get_paginated(
            page,
            size,
            sort_by,
            order
        )
    except ValueError as error:
        raise HTTPException(400, str(error))