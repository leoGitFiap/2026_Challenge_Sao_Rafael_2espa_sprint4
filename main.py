import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# Exceções de Domínio
from exceptions.RegistroNaoEncontradoException import RegistroNaoEncontradoException
from exceptions.DadosInvalidosException import DadosInvalidosException
from exceptions.ClienteDuplicadoException import ClienteDuplicadoException
from exceptions.CRMException import CRMException

# Roteadores
from controllers.web import HomeWeb, CrmWeb
from controllers.api import ProspectanteAPI, ClienteAPI, ProfissionalAPI
from controllers.api import AnaliseAPI

app = FastAPI(
    title="Sistema CRM API REST",
    version="1.0.0",
    description="Implementação completa seguindo princípios REST e DDD."
)

# ==========================================
# TRATAMENTO GLOBAL DE EXCEÇÕES (BOAS PRÁTICAS)
# ==========================================
@app.exception_handler(RegistroNaoEncontradoException)
def not_found_handler(request: Request, exc: RegistroNaoEncontradoException):
    # 404 Not Found para recursos inexistentes
    return JSONResponse(status_code=404, content={"erro": "Não Encontrado", "detalhe": str(exc)})

@app.exception_handler(DadosInvalidosException)
def bad_request_handler(request: Request, exc: DadosInvalidosException):
    # 400 Bad Request para validações de domínio que falharam
    return JSONResponse(status_code=400, content={"erro": "Dados Inválidos", "detalhe": str(exc)})

@app.exception_handler(ClienteDuplicadoException)
def conflict_handler(request: Request, exc: ClienteDuplicadoException):
    # 409 Conflict para violações de unicidade (ex: CPF já existe)
    return JSONResponse(status_code=409, content={"erro": "Conflito de Regra de Negócio", "detalhe": str(exc)})

@app.exception_handler(CRMException)
def crm_general_handler(request: Request, exc: CRMException):
    return JSONResponse(status_code=400, content={"erro": "Erro de Processamento", "detalhe": str(exc)})

# ==========================================
# REGISTRO DE ENDPOINTS (HTML e JSON)
# ==========================================

# Rotas Web (HTML)
app.include_router(HomeWeb.router)
app.include_router(CrmWeb.router)

# Rotas API (JSON) - Prefixadas com /api/v1
app.include_router(ProspectanteAPI.router)
app.include_router(ClienteAPI.router)
app.include_router(ProfissionalAPI.router)
app.include_router(AnaliseAPI.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)