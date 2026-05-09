from fastapi import APIRouter, Depends, status
from typing import List
from application.schemas.ProspectanteSchema import ProspectanteCreate, ProspectanteResponse
from entities.Prospectante import Prospectante
from repositories.OracleRepository import OracleRepository
from repositories.ProspectanteRepository import ProspectanteRepository
from pydantic import BaseModel
from entities.enums import FaseFunil
from repositories.HistoricoRepository import HistoricoRepository

router = APIRouter(prefix="/api/v1/prospectantes", tags=["API - Prospectantes"])

def get_db():
    repo = OracleRepository()
    repo.conectar()
    try:
        yield repo.connection
    finally:
        if repo.connection:
            repo.connection.close()

@router.get("/", response_model=List[ProspectanteResponse], status_code=status.HTTP_200_OK)
def listar_prospectantes(conn = Depends(get_db)):
    """Retorna a lista de todos os prospectantes (Verbo: GET, Status: 200 OK)"""
    repo = ProspectanteRepository(conn)
    return repo.listar_todos()

@router.post("/", status_code=status.HTTP_201_CREATED)
def criar_prospectante(payload: ProspectanteCreate, conn = Depends(get_db)):
    """Cria um novo prospectante (Verbo: POST, Status: 201 Created)"""
    repo = ProspectanteRepository(conn)
    novo_prospectante = Prospectante(**payload.model_dump())
    repo.cadastrar(novo_prospectante)
    return {"mensagem": "Prospectante criado com sucesso", "id": novo_prospectante.id}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_prospectante(id: int, conn = Depends(get_db)):
    """Remove um prospectante. Status ideal para deleção é 204 No Content."""
    repo = ProspectanteRepository(conn)
    repo.excluir(id)
    return None

class AtualizarFasePayload(BaseModel):
    nova_fase: FaseFunil

@router.patch("/{id}/fase", status_code=status.HTTP_200_OK)
def mover_prospectante_kanban(id: int, payload: AtualizarFasePayload, conn = Depends(get_db)):
    """Atualiza a fase no Kanban via requisição AJAX/Fetch do navegador."""
    repo_prosp = ProspectanteRepository(conn)
    repo_hist = HistoricoRepository(conn)
    
    # Atualiza a fase no banco
    repo_prosp.atualizar_fase(id, payload.nova_fase.value)
    
    # Registra no Log de Auditoria
    repo_hist.registrar_acao(
        entidade="Prospectante", 
        registro_id=id, 
        descricao=f"Movido no Kanban para a fase: {payload.nova_fase.value}"
    )
    return {"mensagem": "Fase atualizada com sucesso."}