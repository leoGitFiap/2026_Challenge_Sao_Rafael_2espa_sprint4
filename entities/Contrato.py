from entities.Cliente import Cliente
from entities.Vendedor import Vendedor

class Contrato:
    def __init__(self, cliente: Cliente, vendedor: Vendedor, valor: float, id: int = None):
        self.id = id
        self.cliente = cliente
        self.vendedor = vendedor
        self.valor = valor