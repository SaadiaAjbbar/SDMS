from pydantic import BaseModel, ConfigDict


# Schema commun
class ZoneBase(BaseModel):
    nom: str
    code_postal: str


# Schema pour créer une zone
class ZoneCreate(ZoneBase):
    pass


# Schema pour modifier une zone
class ZoneUpdate(ZoneBase):
    pass


# Schema pour retourner une zone
class ZoneResponse(ZoneBase):
    id: int

    model_config = ConfigDict(from_attributes=True)