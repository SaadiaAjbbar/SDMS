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

    def get_paginated(
        self,
        page: int,
        size: int,
        sort_by: str = "id",
        order: str = "asc"
    ):
        allowed_fields = {
            "id": Colis.id,
            "poids": Colis.poids,
            "date_creation": Colis.date_creation,
            "priorite": Colis.priorite
        }

        if sort_by not in allowed_fields:
            raise ValueError("Invalid sort field")

        if order not in ["asc", "desc"]:
            raise ValueError("Invalid sort order")

        column = allowed_fields[sort_by]

        query = self.session.query(Colis)

        if order == "desc":
            query = query.order_by(column.desc())
        else:
            query = query.order_by(column.asc())

        from app.core.pagination import paginate_query

        return paginate_query(query, page, size)