from entities.enums import TipoAtendente
from entities.Endereco import Endereco

class Atendente:
    def __init__(self, nome: str, cpf: str, email: str, telefone: str, endereco: Endereco, tipo: TipoAtendente, id: int = None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
        self.tipo = tipo