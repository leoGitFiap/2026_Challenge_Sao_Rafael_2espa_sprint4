from entities.enums import AreaDeInteresse, FaseFunil

class Prospectante:
    def __init__(self, nome: str, email: str, telefone: str, area_de_interesse: AreaDeInteresse, fase: FaseFunil = FaseFunil.NOVO_LEAD, id: int = None):
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.area_de_interesse = area_de_interesse
        self.fase = fase # Nova propriedade para o Kanban