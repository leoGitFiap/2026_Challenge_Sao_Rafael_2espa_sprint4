import os
from fastapi import APIRouter, Request, Form, Depends, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from application.services.GrafoService import GrafoService

# Entidades e Enums
from entities.Prospectante import Prospectante
from entities.Cliente import Cliente
from entities.Vendedor import Vendedor
from entities.Endereco import Endereco
from entities.enums import AreaDeInteresse, Status, Qualificacao

# Repositórios
from repositories.OracleRepository import OracleRepository
from repositories.ProspectanteRepository import ProspectanteRepository
from repositories.ClienteRepository import ClienteRepository
from repositories.ProfissionalRepository import ProfissionalRepository
from repositories.HistoricoRepository import HistoricoRepository

# Criando o Router para as rotas Web (HTML)
router = APIRouter(tags=["CRM Flow (HTML)"])

# Configuração do Jinja2
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# Injeção de dependência do Banco de Dados
def get_db():
    repo = OracleRepository()
    repo.conectar()
    try:
        yield repo.connection
    finally:
        if repo.connection:
            repo.connection.close()

# ==========================================
# 1. CADASTRO DE PROSPECTANTES
# ==========================================
@router.get("/prospectantes/novo")
def form_novo_prospectante(request: Request):
    return templates.TemplateResponse(request=request, name="form_prospectante.html")

@router.post("/prospectantes/novo")
def cadastrar_prospectante(
    nome: str = Form(...), email: str = Form(...), telefone: str = Form(...), 
    area: str = Form(...), conn = Depends(get_db)
):
    repo = ProspectanteRepository(conn)
    novo_prospectante = Prospectante(nome=nome, email=email, telefone=telefone, area_de_interesse=AreaDeInteresse(area))
    repo.cadastrar(novo_prospectante)
    return RedirectResponse(url="/prospectantes", status_code=status.HTTP_303_SEE_OTHER)

@router.get("/prospectantes")
def listar_prospectantes(request: Request, conn = Depends(get_db)):
    repo = ProspectanteRepository(conn)
    prospectantes = repo.listar_todos()
    return templates.TemplateResponse(request=request, name="lista_prospectantes.html", context={"prospectantes": prospectantes})


# ==========================================
# 2. TRANSFORMAÇÃO EM CLIENTE
# ==========================================
@router.get("/clientes/transformar/{id_prospectante}")
def form_transformar_cliente(request: Request, id_prospectante: int, conn = Depends(get_db)):
    repo_prosp = ProspectanteRepository(conn)
    prospectante = repo_prosp.buscar_por_id(id_prospectante)
    return templates.TemplateResponse(request=request, name="form_cliente.html", context={"prospectante": prospectante})

@router.post("/clientes/transformar/{id_prospectante}")
def processar_transformacao(
    id_prospectante: int, nome: str = Form(...), email: str = Form(...), telefone: str = Form(...),
    cpf: str = Form(...), rua: str = Form(...), numero: str = Form(...), bairro: str = Form(...),
    cidade: str = Form(...), uf: str = Form(...), cep: str = Form(...), conn = Depends(get_db)
):
    repo_cli = ClienteRepository(conn)
    repo_prosp = ProspectanteRepository(conn)
    
    endereco = Endereco(rua, numero, bairro, cidade, uf, cep)
    novo_cliente = Cliente(nome, cpf, email, telefone, endereco)
    
    repo_cli.cadastrar(novo_cliente)
    repo_prosp.excluir(id_prospectante) # Remove da base de prospectantes após a conversão
    
    return RedirectResponse(url="/clientes", status_code=status.HTTP_303_SEE_OTHER)


# ==========================================
# 3. GESTÃO DE CLIENTES (ATENDIMENTO)
# ==========================================
@router.get("/clientes")
def listar_clientes(request: Request, conn = Depends(get_db)):
    repo = ClienteRepository(conn)
    clientes = repo.listar_todos()
    return templates.TemplateResponse(request=request, name="lista_clientes.html", context={"clientes": clientes})

@router.post("/clientes/{id_cliente}/atender")
def iniciar_atendimento(id_cliente: int, conn = Depends(get_db)):
    repo = ClienteRepository(conn)
    repo.atualizar_status(id_cliente, Status.EM_ATENDIMENTO)
    return RedirectResponse(url="/clientes", status_code=status.HTTP_303_SEE_OTHER)


# ==========================================
# 4. GESTÃO DE PROFISSIONAIS (RH)
# ==========================================
@router.get("/profissionais")
def listar_profissionais(request: Request, conn = Depends(get_db)):
    repo = ProfissionalRepository(conn)
    vendedores = repo.listar_vendedores()
    return templates.TemplateResponse(request=request, name="lista_profissionais.html", context={"profissionais": vendedores})

@router.get("/profissionais/novo")
def form_novo_profissional(request: Request):
    return templates.TemplateResponse(request=request, name="form_profissional.html")

@router.post("/profissionais/novo")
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


# ==========================================
# 5. ANÁLISE DE FLUXO (GRAFOS E DIJKSTRA)
# ==========================================
@router.get("/analise-fluxo")
def pagina_analise_grafo(request: Request):
    """Renderiza a página com o resultado do algoritmo de Dijkstra"""
    servico = GrafoService()
    caminho_ideal, custo_total = servico.calcular_menor_caminho('Lead', 'Confirmacao')
    
    # Passamos o caminho, o custo e o dicionário do grafo para o Jinja2 renderizar
    context = {
        "caminho_ideal": caminho_ideal,
        "custo_total": custo_total,
        "grafo": servico.grafo
    }
    return templates.TemplateResponse(request=request, name="analise_grafo.html", context=context)

# ROTA: Quadro Kanban
@router.get("/prospectantes/kanban")
def quadro_kanban(request: Request, conn = Depends(get_db)):
    repo = ProspectanteRepository(conn)
    prospectantes = repo.listar_todos()
    return templates.TemplateResponse(request=request, name="kanban_prospectantes.html", context={"prospectantes": prospectantes})

# ROTA: Log de Auditoria
@router.get("/auditoria")
def log_auditoria(request: Request, conn = Depends(get_db)):
    repo = HistoricoRepository(conn)
    historico = repo.listar_ultimas_acoes(limite=100)
    return templates.TemplateResponse(request=request, name="lista_historico.html", context={"historico": historico})