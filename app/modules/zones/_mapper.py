from app.modules.zones.model import Zone
from app.modules.zones.schema import ZoneCreate, ZoneResponse


# Schema vers SQLAlchemy Model
def zone_create_to_model(zone_data: ZoneCreate) -> Zone:
    return Zone(**zone_data.model_dump())


# SQLAlchemy Model vers Pydantic Response
def zone_model_to_response(zone: Zone) -> ZoneResponse:
    return ZoneResponse.model_validate(zone)