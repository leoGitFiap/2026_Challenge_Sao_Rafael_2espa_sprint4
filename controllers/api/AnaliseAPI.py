from fastapi import APIRouter, status
from application.services.GrafoService import GrafoService

router = APIRouter(prefix="/api/v1/analise", tags=["API - Análise de Fluxo (Grafos)"])

@router.get("/melhor-caminho-venda", status_code=status.HTTP_200_OK)
def obter_melhor_caminho_crm():
    """Calcula o caminho mais rápido entre Lead e Confirmação no CRM usando Dijkstra."""
    servico = GrafoService()
    caminho_ideal, custo_total = servico.calcular_menor_caminho('Lead', 'Confirmacao')
    
    return {
        "analise": "Otimização de Fluxo CRM",
        "algoritmo": "Dijkstra",
        "caminho_ideal": caminho_ideal,
        "custo_total_horas": custo_total,
        "interpretacao": (
            "O caminho calculado representa o menor esforço (em horas/custo) "
            "para converter um prospectante em cliente confirmado."
        )
    }