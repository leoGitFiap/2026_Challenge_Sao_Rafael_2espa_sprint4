from pydantic import BaseModel, EmailStr
from entities.enums import AreaDeInteresse

class ProspectanteCreate(BaseModel):
    nome: str
    email: EmailStr
    telefone: str
    area_de_interesse: AreaDeInteresse

class ProspectanteResponse(ProspectanteCreate):
    id: int
    class Config:
        from_attributes = True