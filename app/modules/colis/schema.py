from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.modules.colis.enums import StatutColis, PrioriteColis


class ColisBase(BaseModel):
    description: str
    poids: float = Field(gt=0)
    ville_destination: str
    priorite: PrioriteColis

    id_client_expediteur: int
    id_destinataire: int
    id_zone: int


class ColisCreate(ColisBase):
    pass


class ColisUpdateStatut(BaseModel):
    statut: StatutColis
    commentaire: str | None = None


class ColisAssignLivreur(BaseModel):
    id_livreur: int


class ColisResponse(ColisBase):
    id: int
    statut: StatutColis
    id_livreur: int | None
    date_creation: datetime

    model_config = ConfigDict(from_attributes=True)