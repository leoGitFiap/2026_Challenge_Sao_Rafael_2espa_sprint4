# ==========================================
# MODELOS DE DOMÍNIO (ENTITIES)
# ==========================================

class Consulta:
    """Representa a entidade Consulta para processamento de agendamento."""

    def __init__(self, id_medico, inicio, fim):
        self.id_medico = id_medico
        self.inicio = inicio
        self.fim = fim