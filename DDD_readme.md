# Implementação de Domain-Driven Design (DDD) e Padrões de Projeto

Este documento detalha como os requisitos arquiteturais e os princípios de Domain-Driven Design (DDD) foram integrados à solução, promovendo o desacoplamento de componentes e a manutenibilidade do código.

## 1. Modelagem de Domínio (`entities/`)

O domínio da aplicação foi isolado de bibliotecas externas e tecnologias de persistência. A pasta `entities/` contém:
- Entidades: Objetos com identidade única e ciclo de vida próprio. Localização: `entities/Cliente.py`, `entities/Prospectante.py`, `entities/Vendedor.py`.
- Objetos de Valor (Value Objects): Objetos identificados por seus atributos, sem identidade própria. Localização: `entities/Endereco.py`, utilizado para compor as entidades principais.
- Enumerações: Padronização de estados e fases. Localização: `entities/enums.py` (contém `Status`, `FaseFunil`, `Qualificacao`).

## 2. Abstração de Acesso a Dados (`repositories/`)

Para evitar o acoplamento entre regras de negócio e infraestrutura de banco de dados, implementou-se o Padrão Repository (Repository Pattern).
- Localização: Arquivos como `repositories/ClienteRepository.py` e `repositories/HistoricoRepository.py`.
- Função: Estes repositórios recebem as entidades puras como parâmetro e realizam a conversão para instruções SQL compatíveis com o banco de dados Oracle (`oracledb`). Os controladores desconhecem a estrutura do banco de dados.

## 3. Transferência e Validação de Dados (`application/schemas/`)

O sistema não transita as entidades de banco de dados diretamente para o tráfego HTTP. Utilizou-se o padrão DTO (Data Transfer Object).
- Localização: `application/schemas/GeralSchema.py`, `ProspectanteSchema.py`, entre outros.
- Função: Através da biblioteca Pydantic, assegura-se que as requisições HTTP (criação ou atualização) contenham tipos primitivos corretos e sigam as regras estruturais antes de atingirem a camada de serviço.

## 4. Conformidade RESTful e Controladores (`controllers/`)

Atendendo aos requisitos de exposição de recursos, o sistema realiza uma separação estrita:
- Controladores Web (`controllers/web/CrmWeb.py`): Manipulam formulários HTML (`Form`) e retornam visualizações Jinja2 (`TemplateResponse`).
- Controladores API (`controllers/api/`): Utilizam os verbos HTTP corretos (`GET`, `POST`, `PATCH`, `DELETE`) e retornam códigos de status apropriados (`201 Created`, `204 No Content`, `200 OK`). 

## 5. Injeção de Dependência e Tratamento de Exceções

- Injeção de Dependência: Localizada nas assinaturas das funções de rota (ex: `conn = Depends(get_db)`), assegura que os repositórios recebam a conexão de banco de dados apropriada e que a mesma seja encerrada corretamente após a requisição.
- Tratamento Global de Exceções: Localizado em `main.py`. As regras de negócio disparam exceções de domínio (ex: `ClienteDuplicadoException` presente na pasta `exceptions/`). O orquestrador global captura estas exceções e as traduz em respostas HTTP adequadas (ex: status HTTP 409 para conflitos), mantendo o escopo dos roteadores focado exclusivamente no controle de fluxo.