from fastapi import APIRouter, Depends, HTTPException

from app.modules.livreurs.schema import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)
from app.modules.livreurs.service import (
    ServiceLivreur,
    LivreurNotFoundError
)
from app.core.dependencies import get_livreur_service


router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(
    data: LivreurCreate,
    service: ServiceLivreur = Depends(get_livreur_service)
):
    return service.create(data)


@router.get("/", response_model=list[LivreurResponse])
def get_all_livreurs(
    service: ServiceLivreur = Depends(get_livreur_service)
):
    return service.get_all()


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(
    livreur_id: int,
    service: ServiceLivreur = Depends(get_livreur_service)
):
    try:
        return service.get_by_id(livreur_id)
    except LivreurNotFoundError:
        raise HTTPException(404, "Livreur not found")


@router.put("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(
    livreur_id: int,
    data: LivreurUpdate,
    service: ServiceLivreur = Depends(get_livreur_service)
):
    try:
        return service.update(livreur_id, data)
    except LivreurNotFoundError:
        raise HTTPException(404, "Livreur not found")


@router.delete("/{livreur_id}", status_code=204)
def delete_livreur(
    livreur_id: int,
    service: ServiceLivreur = Depends(get_livreur_service)
):
    try:
        service.delete(livreur_id)
    except LivreurNotFoundError:
        raise HTTPException(404, "Livreur not found")