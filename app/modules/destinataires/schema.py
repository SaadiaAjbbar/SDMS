from pydantic import BaseModel, ConfigDict


class DestinataireBase(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class DestinataireCreate(DestinataireBase):
    pass


class DestinataireResponse(DestinataireBase):
    id: int

    model_config = ConfigDict(from_attributes=True)