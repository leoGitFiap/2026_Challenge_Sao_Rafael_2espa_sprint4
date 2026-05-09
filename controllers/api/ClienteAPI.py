from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from entities.enums import Status
from repositories.OracleRepository import OracleRepository
from repositories.ClienteRepository import ClienteRepository

router = APIRouter(prefix="/api/v1/clientes", tags=["API - Clientes"])

def get_db():
    # ... mesma injeção de dependência ...
    repo = OracleRepository()
    repo.conectar()
    try:
        yield repo.connection
    finally:
        if repo.connection:
            repo.connection.close()

class StatusUpdate(BaseModel):
    novo_status: Status

@router.get("/", status_code=status.HTTP_200_OK)
def listar_clientes(conn = Depends(get_db)):
    """Verbo GET: Busca recursos."""
    repo = ClienteRepository(conn)
    return repo.listar_todos()

@router.patch("/{id}/status", status_code=status.HTTP_200_OK)
def atualizar_status_cliente(id: int, payload: StatusUpdate, conn = Depends(get_db)):
    """
    Verbo PATCH: Usado adequadamente para atualização PARCIAL do recurso.
    Diferente do PUT que exige a substituição do objeto inteiro.
    """
    repo = ClienteRepository(conn)
    repo.atualizar_status(id, payload.novo_status)
    return {"mensagem": f"Status do cliente {id} atualizado para {payload.novo_status.value}"}