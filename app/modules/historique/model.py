from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum as SQLEnum,
    ForeignKey,
    String,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.modules.colis.enums import StatutColis


class HistoriqueLivraison(Base):

    __tablename__ = "historique_livraison"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    id_colis: Mapped[int] = mapped_column(
        ForeignKey("colis.id", ondelete="CASCADE"),
        nullable=False
    )

    statut: Mapped[StatutColis] = mapped_column(
        SQLEnum(
            StatutColis,
            name="statut_colis",
            values_callable=lambda enum: [e.value for e in enum]
        ),
        nullable=False
    )

    date_changement: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    commentaire: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    colis = relationship(
        "Colis",
        back_populates="historiques"
    )