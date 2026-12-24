from fastapi import APIRouter, Depends, HTTPException, status

from app.modules.zones.schema import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)

from app.modules.zones.service import (
    ServiceZone,
    ZoneNotFoundError
)

from app.core.dependencies import get_zone_service


router = APIRouter(
    prefix="/zones",
    tags=["Zones"]
)


# CREATE
@router.post(
    "/",
    response_model=ZoneResponse,
    status_code=status.HTTP_201_CREATED
)
def create_zone(
    zone_data: ZoneCreate,
    service: ServiceZone = Depends(get_zone_service)
):
    return service.addzone(zone_data)


# READ ALL
@router.get(
    "/",
    response_model=list[ZoneResponse]
)
def get_all_zones(
    service: ServiceZone = Depends(get_zone_service)
):
    return service.get_all_zones()


# READ BY ID
@router.get(
    "/{zone_id}",
    response_model=ZoneResponse
)
def get_zone_by_id(
    zone_id: int,
    service: ServiceZone = Depends(get_zone_service)
):
    try:
        return service.get_zone_by_id(zone_id)

    except ZoneNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found"
        )


# UPDATE
@router.put(
    "/{zone_id}",
    response_model=ZoneResponse
)
def update_zone(
    zone_id: int,
    zone_data: ZoneUpdate,
    service: ServiceZone = Depends(get_zone_service)
):
    try:
        return service.update_zone(zone_id, zone_data)

    except ZoneNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found"
        )


# DELETE
@router.delete(
    "/{zone_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_zone(
    zone_id: int,
    service: ServiceZone = Depends(get_zone_service)
):
    try:
        service.delete_zone(zone_id)

    except ZoneNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Zone not found"
        )