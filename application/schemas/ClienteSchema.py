from pydantic import BaseModel
from typing import Optional, List

class EnderecoIn(BaseModel):
    logradouro: str
    numero: str
    bairro: str
    cidade: str
    estado: str
    cep: str

class ClienteIn(BaseModel):
    nome: str
    cpf: str
    email: Optional[str] = None
    telefone: Optional[str] = None
    status: str = 'EM_ATENDIMENTO'
    endereco: EnderecoIn

class ClienteOut(BaseModel):
    nome: str
    cpf: str
    email: Optional[str] = None
    telefone: Optional[str] = None