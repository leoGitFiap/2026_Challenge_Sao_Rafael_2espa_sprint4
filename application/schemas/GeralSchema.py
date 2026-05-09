from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class EnderecoSchema(BaseModel):
    rua: str = Field(..., min_length=3)
    numero: str
    bairro: str
    cidade: str
    uf: str = Field(..., max_length=2)
    cep: str = Field(..., min_length=8)