import os
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["Views (HTML)"])

# Pega o caminho absoluto da raiz do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

templates = Jinja2Templates(directory=TEMPLATES_DIR)

@router.get("/")
def index_page(request: Request):
    """
    Renderiza a página principal que serve como interface 
    visual e documentação dos endpoints.
    """
    # CORREÇÃO AQUI: Passando request e name explicitamente
    return templates.TemplateResponse(request=request, name="index.html")