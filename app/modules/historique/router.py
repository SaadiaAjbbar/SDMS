from fastapi import APIRouter, Depends

from app.modules.historique.service import ServiceHistorique
from app.core.dependencies import get_historique_service


router = APIRouter(
    prefix="/historique",
    tags=["Historique"]
)


# READ ALL
@router.get("/")
def get_all_historique(
    service: ServiceHistorique = Depends(get_historique_service)
):
    return service.get_all()


# READ BY COLIS
@router.get("/colis/{colis_id}")
def get_historique_by_colis(
    colis_id: int,
    service: ServiceHistorique = Depends(get_historique_service)
):
    return service.get_by_colis_id(colis_id)