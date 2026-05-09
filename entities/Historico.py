from datetime import datetime

class HistoricoAcao:
    def __init__(self, entidade_afetada: str, registro_id: int, descricao: str, data_hora: datetime = None, id: int = None):
        self.id = id
        self.entidade_afetada = entidade_afetada
        self.registro_id = registro_id
        self.descricao = descricao
        self.data_hora = data_hora or datetime.now()