from exceptions.CRMException import CRMException

# ==========================================
# EXCEÇÕES CUSTOMIZADAS
# ==========================================

class DadosInvalidosException(CRMException):
    """Lançada quando os dados fornecidos violam regras de negócio."""
    pass