from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.modules.colis.enums import StatutColis


class HistoriqueBase(BaseModel):
    statut: StatutColis
    commentaire: str | None = None


class HistoriqueCreate(HistoriqueBase):
    id_colis: int


class HistoriqueResponse(HistoriqueBase):
    id: int
    id_colis: int
    date_changement: datetime

    model_config = ConfigDict(from_attributes=True)