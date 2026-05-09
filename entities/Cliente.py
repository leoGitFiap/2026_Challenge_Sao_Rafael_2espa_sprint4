from entities.enums import Status
from entities.Endereco import Endereco

class Cliente:
    def __init__(self, nome: str, cpf: str, email: str, telefone: str, endereco: Endereco, status: Status = Status.LATENTE, id: int = None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.endereco = endereco
        self.status = status

    def iniciar_atendimento(self):
        self.status = Status.EM_ATENDIMENTO

    def concluir_atendimento(self):
        self.status = Status.CONCLUIDO