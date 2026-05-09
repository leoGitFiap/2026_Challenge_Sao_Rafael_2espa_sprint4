from entities.enums import Qualificacao
from entities.Endereco import Endereco

class Vendedor:
    def __init__(self, nome: str, cpf: str, email: str, telefone: str, endereco: Endereco, qualificacao: Qualificacao, id: int = None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
        self.qualificacao = qualificacao