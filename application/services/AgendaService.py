# ==========================================
# CAMADA DE SERVIÇOS (REGRAS DE NEGÓCIO)
# ==========================================

class AgendaService:
    """Encapsula lógicas de processamento e otimização para agendas de profissionais."""

    def __init__(self):
        self.memo = {}

    def calcular_melhor_agenda(self, consultas):
        """
        Implementa a Tarefa 3:
        Prepara os dados ordenando as consultas pelo tempo de término e aciona
        a função recursiva principal.
        """
        c_ordenadas = sorted(consultas, key=lambda x: x.fim)
        self.memo.clear()
        return self._resolver(c_ordenadas, len(c_ordenadas) - 1)

    def _resolver(self, consultas, i):
        """
        Calcula o número máximo de consultas não conflitantes através de recursão.
        Utiliza memoização para prevenir o recálculo de subproblemas sobrepostos.
        """
        if i < 0:
            return 0
        if i in self.memo:
            return self.memo[i]

        ultimo_compativel = -1
        for j in range(i - 1, -1, -1):
            if consultas[j].fim <= consultas[i].inicio:
                ultimo_compativel = j
                break

        op_incluir = 1 + self._resolver(consultas, ultimo_compativel)
        op_pular = self._resolver(consultas, i - 1)

        res = max(op_incluir, op_pular)
        self.memo[i] = res
        return res