from fastapi import APIRouter, Depends, status
from application.schemas.ProfissionalSchema import ProfissionalCreate
from entities.Vendedor import Vendedor
from entities.Endereco import Endereco
from repositories.OracleRepository import OracleRepository
from repositories.ProfissionalRepository import ProfissionalRepository

router = APIRouter(prefix="/api/v1/profissionais", tags=["API - Profissionais"])

def get_db():
    repo = OracleRepository()
    repo.conectar()
    try:
        yield repo.connection
    finally:
        if repo.connection:
            repo.connection.close()

@router.post("/", status_code=status.HTTP_201_CREATED)
def cadastrar_profissional(payload: ProfissionalCreate, conn = Depends(get_db)):
    """Cria um recurso. O status code correto é 201 (Created)."""
    repo = ProfissionalRepository(conn)
    
    endereco = Endereco(**payload.endereco.model_dump())
    vendedor = Vendedor(
        nome=payload.nome, cpf=payload.cpf, email=payload.email, 
        telefone=payload.telefone, qualificacao=payload.qualificacao, endereco=endereco
    )
    
    repo.cadastrar_vendedor(vendedor)
    return {"mensagem": "Profissional registrado com sucesso.", "id": vendedor.id}