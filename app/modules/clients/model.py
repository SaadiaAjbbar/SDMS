from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship

class ClientExpediteur(Base):

    __tablename__ = "clients_expediteurs"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    nom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    prenom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        index=True,
        nullable=False
    )

    telephone: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    adresse: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    colis = relationship(
        "Colis",
        back_populates="client_expediteur"
    )