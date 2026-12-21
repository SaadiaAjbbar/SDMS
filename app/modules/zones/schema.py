from pydantic import BaseModel, ConfigDict


class ZoneBase(BaseModel):
    nom: str
    code_postal: str


class ZoneCreate(ZoneBase):
    pass


class ZoneResponse(ZoneBase):
    id: int

    model_config = ConfigDict(from_attributes=True)