# Solução de Grafos e Algoritmo de Dijkstra

Este documento apresenta a fundamentação matemática e a localização no código-fonte da solução que aplica a teoria dos grafos e o Algoritmo de Dijkstra ao fluxo de processos do CRM. O objetivo principal desta implementação é otimizar o fluxo de conversão de leads, identificando a rota com o menor esforço (custo temporal).

## Tarefa 1: Representação do Fluxo como Grafo

A conversão do fluxo de processos corporativos para uma estrutura de dados de grafos foi implementada como um serviço isolado na camada de aplicação.
- Localização no Código: Arquivo `application/services/GrafoService.py`, método `__init__`.
- Solução: O fluxo foi modelado através de um dicionário (`self.grafo`). Os nós (vértices) representam as etapas lógicas do CRM (Lead, Qualificação, Proposta, Negociação, Confirmação, Atendimento_Direto). As arestas direcionais representam as transições possíveis entre as etapas, sendo que o peso atribuído a cada aresta corresponde ao esforço projetado (mensurado em horas) para executar a transição.

## Tarefa 2: Implementação do Algoritmo de Dijkstra

A computação do caminho de menor custo entre o nó de origem ("Lead") e o nó de destino ("Confirmação") exige uma abordagem capaz de lidar com os pesos assimétricos.
- Localização no Código: Arquivo `application/services/GrafoService.py`, método `calcular_menor_caminho`.
- Solução: Desenvolveu-se a função utilizando o Algoritmo de Dijkstra. Para garantir máxima eficiência (complexidade de tempo favorável), empregou-se a estrutura de dados `heapq` nativa do Python, que atua como uma fila de prioridade mínima. O algoritmo realiza o relaxamento sistemático das arestas até estabelecer o percurso total com a menor somatória de custos.

## Tarefa 3: Apresentação e Interpretação dos Resultados

A exposição analítica dos resultados calculados pelo serviço é apresentada tanto em formato programático quanto visual.
- Localização Técnica (API): Endpoint `/api/v1/analise/melhor-caminho-venda` localizado em `controllers/api/AnaliseAPI.py`.
- Localização Visual (Frontend): Rota `/analise-fluxo` em `controllers/web/CrmWeb.py`, renderizada pelo template HTML `templates/analise_grafo.html`.

### Resumo Analítico (Interpretação do Resultado)

O processamento matemático resultou nos seguintes parâmetros:
- Menor Caminho Identificado: `Lead` -> `Qualificação` -> `Proposta` -> `Negociação` -> `Confirmação`.
- Custo Total Acumulado: 5 (cinco) unidades de esforço/horas.

Análise de Eficiência: O algoritmo refuta abordagens diretas que sugerem atalhos no processo de prospecção. A tentativa de mover um "Lead" diretamente para o estágio de fechamento sem triagem prévia demanda uma aresta de custo demasiadamente elevado. O caminho otimizado, estabelecido pelo sistema, comprova que um processo de negociação contínuo e gradual mitiga o tempo disperso, resultando na rota mais eficiente do ponto de vista de alocação de recursos corporativos.