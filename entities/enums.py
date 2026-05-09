from enum import Enum

class AreaDeInteresse(str, Enum):
    ESTETICA = "ESTETICA"
    SAUDE = "SAUDE"

class Status(str, Enum):
    LATENTE = "LATENTE"
    EM_ATENDIMENTO = "EM_ATENDIMENTO"
    CONCLUIDO = "CONCLUIDO"

class Qualificacao(str, Enum):
    CAPTADOR = "CAPTADOR"
    TECNICO = "TECNICO"

class TipoAtendente(str, Enum):
    AUXILIAR = "AUXILIAR"
    TECNICO = "TECNICO"
    FINANCEIRO = "FINANCEIRO"

class FaseFunil(str, Enum):
    NOVO_LEAD = "NOVO_LEAD"
    QUALIFICADO = "QUALIFICADO"
    PROPOSTA = "PROPOSTA"
    NEGOCIACAO = "NEGOCIACAO"