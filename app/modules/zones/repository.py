from sqlalchemy.orm import Session

from app.modules.zones.model import Zone


class ZoneRepository:

    def __init__(self, session: Session):
        self.session = session

    # CREATE
    def add_zone(self, zone: Zone) -> Zone:
        self.session.add(zone)
        self.session.flush()
        return zone

    # READ ALL
    def get_all_zones(self) -> list[Zone]:
        return self.session.query(Zone).all()

    # READ BY ID
    def get_zone_by_id(self, zone_id: int) -> Zone | None:
        return self.session.query(Zone).filter(
            Zone.id == zone_id
        ).first()

    # UPDATE
    def update_zone(self, zone: Zone) -> Zone:
        self.session.flush()
        return zone

    # DELETE
    def delete_zone(self, zone: Zone) -> None:
        self.session.delete(zone)

    # COMMIT
    def commit(self) -> None:
        self.session.commit()

    # ROLLBACK
    def rollback(self) -> None:
        self.session.rollback()