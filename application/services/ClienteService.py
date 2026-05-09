from exceptions.ClienteDuplicadoException import ClienteDuplicadoException
from exceptions.DadosInvalidosException import DadosInvalidosException
from exceptions.RegistroNaoEncontradoException import RegistroNaoEncontradoException

# ==========================================
# CAMADA DE SERVIÇOS (REGRAS DE NEGÓCIO)
# ==========================================

class ClienteService:
    """Encapsula as regras de negócio referentes à entidade Cliente."""

    def __init__(self, repository):
        """Aplica o padrão de injeção de dependência."""
        self.repository = repository
        self.memo_comparacoes = {}

    def registrar_novo_cliente(self, cliente, dados_endereco):
        """
        Valida os dados de entrada e aciona a persistência do novo cliente.
        Lança exceções em caso de violação de regras ou duplicidade.
        """
        status_permitidos = ['EM_ATENDIMENTO', 'LATENTE', 'CONCLUIDO']
        if cliente.status not in status_permitidos:
            raise DadosInvalidosException("O status informado é inválido.")

        if not cliente.cpf or len(cliente.cpf) != 11:
            raise DadosInvalidosException("O CPF deve conter exatamente 11 dígitos numéricos.")

        clientes_existentes = self.repository.obter_todos_clientes()

        if self._verificar_duplicidade_recursiva(cliente, clientes_existentes, 0):
            raise ClienteDuplicadoException(f"O CPF {cliente.cpf} já encontra-se registrado no sistema.")

        self.repository.salvar_cliente_com_endereco(cliente, dados_endereco)

    def _verificar_duplicidade_recursiva(self, novo, lista, index):
        """
        Implementa a Tarefa 1 e Tarefa 2:
        Busca recursiva em uma coleção de objetos com aplicação de memoização
        para otimização de tempo de execução em análises repetitivas.
        """
        if index >= len(lista):
            return False

        atual = lista[index]
        chave = f"{novo.cpf}-{atual.cpf}"

        # Tarefa 2: Retorno rápido caso a comparação já tenha sido calculada
        if chave in self.memo_comparacoes:
            return self.memo_comparacoes[chave]

        is_duplicado = (novo.cpf == atual.cpf or novo.email == atual.email)

        # Armazena o resultado no cache de memoização
        self.memo_comparacoes[chave] = is_duplicado

        if is_duplicado:
            return True

        # Tarefa 1: Chamada recursiva para o próximo índice
        return self._verificar_duplicidade_recursiva(novo, lista, index + 1)

    def copiar_cliente_para_prospectante(self, id_cliente, area_de_interesse):
        """
        Valida a área informada e coordena a replicação dos dados do cliente
        para a entidade de prospectantes.
        """
        area_formatada = area_de_interesse.strip().upper()
        areas_validas = ['ESTETICA', 'SAUDE']

        if area_formatada not in areas_validas:
            raise DadosInvalidosException("Área de interesse inválida para prospectantes.")

        cliente = self.repository.buscar_cliente_por_id(id_cliente)
        if not cliente:
            raise RegistroNaoEncontradoException("Identificador de cliente não localizado.")

        dados_prospectante = {
            'nome': cliente['nome'],
            'email': cliente['email'],
            'telefone': cliente['telefone'],
            'area_de_interesse': area_formatada
        }

        self.repository.copiar_para_prospectante(id_cliente, dados_prospectante)
        return dados_prospectante['nome']

    def listar_todos_clientes(self):
        """
        Solicita ao repositório a lista completa de clientes.
        Lança exceção caso a base de dados esteja vazia.
        """
        clientes = self.repository.obter_todos_clientes()
        if not clientes:
            raise RegistroNaoEncontradoException("Nenhum cliente registrado na base de dados.")
        return clientes
