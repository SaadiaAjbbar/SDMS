from pydantic import BaseModel, ConfigDict


class LivreurBase(BaseModel):
    nom: str
    prenom: str
    telephone: str
    vehicule: str
    id_zone: int


class LivreurCreate(LivreurBase):
    pass


class LivreurUpdate(LivreurBase):
    pass


class LivreurResponse(LivreurBase):
    id: int

    model_config = ConfigDict(from_attributes=True)