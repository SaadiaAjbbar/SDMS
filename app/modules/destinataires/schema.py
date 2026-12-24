from pydantic import BaseModel, ConfigDict, EmailStr


class DestinataireBase(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    telephone: str
    adresse: str


class DestinataireCreate(DestinataireBase):
    pass


class DestinataireUpdate(DestinataireBase):
    pass


class DestinataireResponse(DestinataireBase):
    id: int

    model_config = ConfigDict(from_attributes=True)