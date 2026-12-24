from sqlalchemy.orm import Session

from app.modules.colis.model import Colis


class ColisRepository:

    def __init__(self, session: Session):
        self.session = session

    # CREATE
    def add(self, colis: Colis) -> Colis:
        self.session.add(colis)
        self.session.flush()
        return colis

    # READ ALL
    def get_all(self) -> list[Colis]:
        return self.session.query(Colis).all()

    # READ BY ID
    def get_by_id(self, colis_id: int) -> Colis | None:
        return self.session.query(Colis).filter(
            Colis.id == colis_id
        ).first()

    # UPDATE
    def update(self, colis: Colis) -> Colis:
        self.session.flush()
        return colis

    # DELETE
    def delete(self, colis: Colis) -> None:
        self.session.delete(colis)

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()