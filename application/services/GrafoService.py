import heapq

class GrafoService:
    """Encapsula a lógica analítica do fluxo do CRM utilizando Grafos."""

    def __init__(self):
        """
        Tarefa 1: Representar o fluxo do CRM como um grafo direcionado.
        Os pesos representam o 'esforço/tempo' (em horas) para passar de uma etapa a outra.
        Exemplo: Tentar vender direto (Atendimento_Direto) sem Qualificar custa 5 horas de esforço.
        """
        self.grafo = {
            'Lead': {'Qualificacao': 1, 'Atendimento_Direto': 5},
            'Qualificacao': {'Proposta': 2, 'Atendimento_Direto': 3},
            'Atendimento_Direto': {'Negociacao': 2},
            'Proposta': {'Negociacao': 1, 'Confirmacao': 4},
            'Negociacao': {'Confirmacao': 1},
            'Confirmacao': {}
        }

    def calcular_menor_caminho(self, inicio: str = 'Lead', destino: str = 'Confirmacao'):
        """
        Tarefa 2: Algoritmo de Dijkstra para encontrar o caminho de menor esforço/custo.
        """
        # Inicializa distâncias com infinito
        distancias = {nodo: float('infinity') for nodo in self.grafo}
        distancias[inicio] = 0
        
        # Fila de prioridade (custo_acumulado, nodo_atual)
        fila_prioridade = [(0, inicio)]
        
        # Dicionário para reconstruir o caminho
        caminhos = {inicio: []}

        while fila_prioridade:
            distancia_atual, nodo_atual = heapq.heappop(fila_prioridade)

            # Se chegamos ao destino, encerramos a busca precocemente (otimização)
            if nodo_atual == destino:
                break

            # Evita processar rotas obsoletas caso já tenhamos achado uma menor antes
            if distancia_atual > distancias[nodo_atual]:
                continue

            for vizinho, peso in self.grafo[nodo_atual].items():
                distancia = distancia_atual + peso

                # Relaxamento da aresta: Se encontramos um atalho, atualizamos a distância
                if distancia < distancias[vizinho]:
                    distancias[vizinho] = distancia
                    caminhos[vizinho] = caminhos[nodo_atual] + [nodo_atual]
                    heapq.heappush(fila_prioridade, (distancia, vizinho))

        caminho_final = caminhos[destino] + [destino]
        custo_total = distancias[destino]
        
        return caminho_final, custo_total