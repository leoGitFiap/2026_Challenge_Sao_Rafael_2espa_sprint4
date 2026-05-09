from pydantic import BaseModel, EmailStr
from application.schemas.GeralSchema import EnderecoSchema
from entities.enums import Qualificacao

class ProfissionalCreate(BaseModel):
    nome: str
    cpf: str
    email: EmailStr
    telefone: str
    qualificacao: Qualificacao
    endereco: EnderecoSchema