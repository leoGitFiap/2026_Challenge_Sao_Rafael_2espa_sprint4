import os
from fastapi import APIRouter, Request, Form, Depends, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from entities.Vendedor import Vendedor
from entities.Endereco import Endereco
from entities.enums import Qualificacao
from repositories.OracleRepository import OracleRepository
from repositories.ProfissionalRepository import ProfissionalRepository

router = APIRouter(prefix="/profissionais", tags=["Profissionais (HTML)"])

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

def get_db():
    repo = OracleRepository()
    repo.conectar()
    try:
        yield repo.connection
    finally:
        if repo.connection:
            repo.connection.close()

@router.get("/")
def listar_profissionais(request: Request, conn = Depends(get_db)):
    repo = ProfissionalRepository(conn)
    vendedores = repo.listar_vendedores()
    return templates.TemplateResponse(request=request, name="lista_profissionais.html", context={"profissionais": vendedores})

@router.get("/novo")
def form_novo_profissional(request: Request):
    return templates.TemplateResponse(request=request, name="form_profissional.html")

@router.post("/novo")
def cadastrar_profissional(
    nome: str = Form(...), cpf: str = Form(...), email: str = Form(...), telefone: str = Form(...),
    qualificacao: str = Form(...), rua: str = Form(...), numero: str = Form(...), bairro: str = Form(...),
    cidade: str = Form(...), uf: str = Form(...), cep: str = Form(...), conn = Depends(get_db)
):
    repo = ProfissionalRepository(conn)
    endereco = Endereco(rua, numero, bairro, cidade, uf, cep)
    novo_vendedor = Vendedor(nome, cpf, email, telefone, endereco, Qualificacao(qualificacao))
    
    repo.cadastrar_vendedor(novo_vendedor)
    
    return RedirectResponse(url="/profissionais", status_code=status.HTTP_303_SEE_OTHER)