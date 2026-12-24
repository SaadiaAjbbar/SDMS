from app.modules.zones._mapper import (
    zone_create_to_model,
    zone_model_to_response
)

from app.modules.zones.repository import ZoneRepository

from app.modules.zones.schema import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)
import logging

logger = logging.getLogger(__name__)

class ZoneNotFoundError(Exception):
    pass


class ServiceZone:

    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    # CREATE
    def addzone(self, zone_data: ZoneCreate) -> ZoneResponse:

        zone = zone_create_to_model(zone_data)

        self.repository.add_zone(zone)

        self.repository.commit()

        return zone_model_to_response(zone)

    # READ ALL
    def get_all_zones(self) -> list[ZoneResponse]:

        zones = self.repository.get_all_zones()

        return [
            zone_model_to_response(zone)
            for zone in zones
        ]

    # READ BY ID
    def get_zone_by_id(self, zone_id: int) -> ZoneResponse:

        zone = self.repository.get_zone_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundError()

        return zone_model_to_response(zone)

    # UPDATE
    def update_zone(
        self,
        zone_id: int,
        zone_data: ZoneUpdate
    ) -> ZoneResponse:

        zone = self.repository.get_zone_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundError()

        zone.nom = zone_data.nom
        zone.code_postal = zone_data.code_postal

        self.repository.update_zone(zone)

        self.repository.commit()

        return zone_model_to_response(zone)

    # DELETE
    def delete_zone(self, zone_id: int) -> None:

        zone = self.repository.get_zone_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundError()

        self.repository.delete_zone(zone)

        self.repository.commit()