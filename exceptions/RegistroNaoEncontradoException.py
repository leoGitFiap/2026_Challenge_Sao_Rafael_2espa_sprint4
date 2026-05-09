from exceptions.CRMException import CRMException

# ==========================================
# EXCEÇÕES CUSTOMIZADAS
# ==========================================

class RegistroNaoEncontradoException(CRMException):
    """Lançada quando uma consulta ao banco de dados não retorna resultados."""
    pass