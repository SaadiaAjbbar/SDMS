from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum as SQLEnum,
    Float,
    ForeignKey,
    String,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.modules.colis.enums import StatutColis, PrioriteColis


class Colis(Base):

    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    description: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    poids: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    statut: Mapped[StatutColis] = mapped_column(
        SQLEnum(
            StatutColis,
            name="statut_colis",
            values_callable=lambda enum: [e.value for e in enum]
        ),
        default=StatutColis.CREE,
        nullable=False
    )

    priorite: Mapped[PrioriteColis] = mapped_column(
        SQLEnum(
            PrioriteColis,
            name="priorite_colis",
            values_callable=lambda enum: [e.value for e in enum]
        ),
        default=PrioriteColis.NORMALE,
        nullable=False
    )

    ville_destination: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    date_creation: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="SET NULL"),
        nullable=True
    )

    id_client_expediteur: Mapped[int] = mapped_column(
        ForeignKey("clients_expediteurs.id"),
        nullable=False
    )

    id_destinataire: Mapped[int] = mapped_column(
        ForeignKey("destinataires.id"),
        nullable=False
    )

    id_zone: Mapped[int] = mapped_column(
        ForeignKey("zones.id"),
        nullable=False
    )

    livreur = relationship(
        "Livreur",
        back_populates="colis"
    )

    client_expediteur = relationship(
        "ClientExpediteur",
        back_populates="colis"
    )

    destinataire = relationship(
        "Destinataire",
        back_populates="colis"
    )

    zone = relationship(
        "Zone",
        back_populates="colis"
    )

    historiques = relationship(
        "HistoriqueLivraison",
        back_populates="colis",
        passive_deletes=True
    )