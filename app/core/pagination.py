from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):

    items: list[T]

    total: int
    page: int
    size: int
    total_pages: int

    model_config = ConfigDict(from_attributes=True)
    from math import ceil

    from sqlalchemy.orm import Query

    def paginate_query(
        query: Query,
        page: int,
        size: int
    ):
        total = query.count()

        items = (
            query
            .offset((page - 1) * size)
            .limit(size)
            .all()
        )

        total_pages = ceil(total / size) if total > 0 else 0

        return {
            "items": items,
            "total": total,
            "page": page,
            "size": size,
            "total_pages": total_pages
        }
from math import ceil

from sqlalchemy.orm import Query


def paginate_query(
    query: Query,
    page: int,
    size: int
):
    total = query.count()

    items = (
        query
        .offset((page - 1) * size)
        .limit(size)
        .all()
    )

    total_pages = ceil(total / size) if total > 0 else 0

    return {
        "items": items,
        "total": total,
        "page": page,
        "size": size,
        "total_pages": total_pages
    }