from exceptions.CRMException import CRMException

# ==========================================
# EXCEÇÕES CUSTOMIZADAS
# ==========================================

class ClienteDuplicadoException(CRMException):
    """Lançada quando há tentativa de inserir um cliente já existente."""
    pass