# Sistema de Gestão de Relacionamento (CRM) - Visão Geral

## Projeto Realizado por:
* Leonardo Fernandes Mesquita, RM:559623
* Guilherme Augusto Caseiro, RM:559765

Este documento apresenta a especificação técnica e estrutural do sistema de Gestão de Relacionamento (CRM) desenvolvido em linguagem Python, utilizando o framework FastAPI. O sistema foi projetado para gerenciar o ciclo de vida de clientes, desde a fase de prospecção até o atendimento ativo, incluindo também a gestão de recursos humanos (profissionais) e análise matemática do fluxo de vendas.

## Funcionalidades Principais Implementadas

1. Gestão de Prospectantes (Kanban): Interface interativa que permite o avanço de leads através das fases do funil de vendas (Novo Lead, Qualificado, Proposta, Negociação).
2. Conversão de Clientes: Mecanismo de migração de um prospectante para a carteira de clientes ativos, exigindo a complementação de dados cadastrais.
3. Gestão de Profissionais: Módulo para cadastro e controle da equipe de atendimento, incluindo captação e operação técnica.
4. Log de Auditoria: Sistema de rastreabilidade que registra operações críticas (como alterações de status ou fases) com registro de data, hora e módulo afetado.
5. Análise de Fluxo via Grafos: Módulo analítico que emprega o algoritmo de Dijkstra para identificar a rota de menor esforço no processo de conversão de vendas.

## Arquitetura e Estrutura de Diretórios

O projeto foi estruturado com base em princípios de separação de responsabilidades (Separation of Concerns). O código-fonte está distribuído da seguinte maneira:

- `main.py`: Arquivo de inicialização do servidor, onde ocorre o registro de rotas (routers) e a configuração do tratamento global de exceções.
- `application/`: Diretório que contém os serviços de domínio e validações.
  - `application/schemas/`: Contém os Data Transfer Objects (DTOs) implementados com a biblioteca Pydantic para validação estrita de dados de entrada e saída.
  - `application/services/`: Contém regras de negócio isoladas, como o `GrafoService.py`.
- `controllers/`: Camada de apresentação e roteamento HTTP.
  - `controllers/api/`: Controladores que retornam estritamente o formato JSON (RESTful).
  - `controllers/web/`: Controladores que retornam páginas HTML processadas no lado do servidor.
- `entities/`: Contém as classes puras de domínio e enumerações, sem dependência de frameworks externos.
- `repositories/`: Camada de infraestrutura responsável pela comunicação direta com o banco de dados Oracle, abstraindo instruções SQL.
- `templates/`: Arquivos HTML estruturados para renderização com a biblioteca Jinja2, incluindo o arquivo principal `base.html` que fornece a interface padronizada do sistema.

## Instruções para Execução

1. Certifique-se de que o ambiente possui a versão apropriada do Python instalada.
2. Instale as dependências requeridas utilizando o gerenciador de pacotes:
   `pip install fastapi uvicorn pydantic jinja2 oracledb`
3. Inicie a aplicação a partir do diretório raiz do projeto:
   `uvicorn main:app --reload`
4. Acesse os endpoints através do navegador local ou cliente HTTP (porta 8000). A documentação interativa da API está disponível no caminho `/docs`.