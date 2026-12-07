<div align="center">

# Mandados Intel

### Sistema de inteligência e gestão de mandados de prisão

**Aplicação web para organização, consulta e visualização geográfica de informações relacionadas à gestão de mandados.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Status](https://img.shields.io/badge/status-MVP%20em%20desenvolvimento-orange)

</div>

---

## Visão geral

O **Mandados Intel** é um projeto de aplicação web concebido para apoiar a gestão e a inteligência operacional relacionada ao cumprimento de mandados de prisão. A proposta reúne cadastro e consulta de registros, informações de pessoas e endereços e visualização geográfica em mapa.

O projeto está em estágio de MVP e concentra-se na fundação técnica: aplicação FastAPI, autenticação baseada em sessão, persistência relacional e interface geográfica inicial.

> **Aviso:** projeto em desenvolvimento. Não está pronto para uso operacional. Utilize exclusivamente dados fictícios em desenvolvimento e testes. Não publique dados pessoais, documentos, endereços reais ou informações operacionais sensíveis.

## Objetivos

- Organizar informações de mandados, pessoas e endereços em um modelo relacional.
- Disponibilizar interface web com visualização geográfica.
- Construir API REST para consulta dos registros.
- Implementar autenticação e controles de segurança desde a fundação.
- Manter ambiente local reproduzível com Docker Compose.
- Evoluir para arquitetura modular, testável e auditável.

## Arquitetura

A solução é executada localmente com Docker Compose. O navegador acessa páginas servidas pelo FastAPI e consome endpoints HTTP/JSON. O backend utiliza PostgreSQL para persistência e Redis para sessões e mecanismos auxiliares de proteção da autenticação.

### 1. Arquitetura de containers

![Arquitetura de containers](docs/architecture/container-architecture.svg)

### 2. Camadas lógicas da aplicação

![Camadas da aplicação](docs/architecture/application-layers.svg)

### 3. Modelo conceitual de dados

![Modelo conceitual de dados](docs/architecture/data-model-concept.svg)

> **Nota:** os diagramas representam a visão arquitetural e a intenção de evolução. O modelo de dados é conceitual e não substitui o schema efetivamente implementado no SQLAlchemy. Consulte o código-fonte para o estado real de cada componente.

## Stack tecnológica

| Camada | Tecnologia | Responsabilidade |
|---|---|---|
| Interface | HTML, Tailwind CSS e JavaScript | Páginas web e interação |
| Mapa | Leaflet + OpenStreetMap | Visualização geográfica |
| Backend | Python 3.12, FastAPI e Uvicorn | API REST e entrega das páginas |
| ORM | SQLAlchemy 2 | Mapeamento objeto-relacional |
| Validação | Pydantic | Validação de entrada e saída |
| Banco relacional | PostgreSQL 16 | Persistência |
| Sessões e limites | Redis 7 | Sessões server-side e rate limiting |
| Senhas | Argon2id via Passlib | Hash e verificação de senhas |
| Ambiente | Docker Compose | Orquestração local |

## Estrutura do repositório

```text
mandados-intel/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   └── security.py
│   │   ├── models/
│   │   │   ├── mandado.py
│   │   │   └── user.py
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   └── mandados.py
│   │   ├── schemas/
│   │   │   └── auth.py
│   │   └── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── docs/
│   └── architecture/
│       ├── application-layers.svg
│       ├── container-architecture.svg
│       └── data-model-concept.svg
├── .env.example
└── docker-compose.yml
```

## Funcionalidades presentes no código

- [x] Aplicação FastAPI e documentação automática da API.
- [x] Conexão com PostgreSQL por SQLAlchemy.
- [x] Modelos iniciais de usuário, pessoa, endereço e mandado.
- [x] Hash de senha com Argon2id.
- [x] Sessões server-side armazenadas no Redis.
- [x] Regeneração de sessão após login.
- [x] Rate limiting de login por IP e identificador de conta.
- [x] Bloqueio temporário após tentativas malsucedidas.
- [x] Registro de eventos relacionados à autenticação no Redis.
- [x] Endpoint inicial de listagem de mandados.
- [x] Dashboard com mapa Leaflet e listagem dos registros.
- [x] Ambiente local com Docker Compose.

## Execução local

### Pré-requisitos

- Git
- Docker Engine ou Docker Desktop
- Docker Compose v2

### 1. Clonar o repositório

```bash
git clone https://github.com/bbarbosa-lab/mandados-intel.git
cd mandados-intel
```

### 2. Configurar variáveis de ambiente

```bash
cp .env.example .env
```

Revise os valores de `.env`. Não utilize credenciais de desenvolvimento em ambientes compartilhados ou de produção.

### 3. Iniciar os serviços

```bash
docker compose up --build
```

A aplicação ficará disponível em:

- Interface: http://localhost:8000
- Documentação OpenAPI: http://localhost:8000/docs
- PostgreSQL: serviço interno `db`
- Redis: serviço interno `redis`

Para encerrar:

```bash
docker compose down
```

Para encerrar e remover também os volumes persistentes (operação destrutiva para os dados locais):

```bash
docker compose down -v
```

## Segurança e proteção de dados

A implementação inicial inclui controles voltados à autenticação:

- Hash de senhas com Argon2id.
- Sessões armazenadas no servidor via Redis.
- Cookie de sessão com atributos HttpOnly e SameSite configuráveis.
- Regeneração de sessão no login.
- Limitação de tentativas por IP e conta.
- Bloqueio temporário de conta.
- Respostas uniformes para falhas de autenticação.
- Registro de eventos de autenticação.

### Limitações conhecidas antes de qualquer uso real

A presença de controles de autenticação não significa que o sistema esteja seguro para produção. A revisão do código identificou pontos que precisam ser tratados:

1. O endpoint de listagem de mandados ainda não aplica dependência de autenticação/autorização.
2. As páginas de dashboard não possuem proteção de acesso implementada.
3. O campo de papel do usuário existe, mas RBAC e autorização por recurso ainda não estão implementados.
4. O registro público de usuários precisa de política de provisionamento e administração.
5. O projeto cria tabelas e dados de demonstração durante a inicialização; precisa de migrações versionadas e seed isolado.
6. A política de falha do Redis no rate limiting permite a continuidade da autenticação quando o Redis falha; isso exige decisão explícita de segurança.
7. São necessários testes automatizados, revisão de logs, gestão de segredos e hardening da implantação.

**Não insira dados pessoais, documentos, endereços reais ou informações operacionais sensíveis neste repositório.** Antes de qualquer uso institucional, será necessária avaliação jurídica, de segurança, privacidade, governança e autorização formal.

## Roadmap técnico

### Fundação e confiabilidade
- [ ] Separar inicialização, rotas, serviços e persistência.
- [ ] Adotar Alembic para migrações.
- [ ] Criar testes unitários e de integração.
- [ ] Remover seed de demonstração do startup e isolá-lo em comando próprio.
- [ ] Implementar health checks e tratamento consistente de falhas.

### Segurança e governança
- [ ] Exigir autenticação em todas as rotas privadas.
- [ ] Implementar RBAC e autorização por escopo.
- [ ] Definir provisionamento seguro de usuários.
- [ ] Implementar trilha de auditoria para leitura e alteração de registros.
- [ ] Revisar rate limiting, lockout e comportamento em indisponibilidade do Redis.
- [ ] Definir política de retenção, minimização e proteção de dados.

### Domínio e API
- [ ] Formalizar regras e estados do domínio de mandados.
- [ ] Definir contratos de API com schemas específicos.
- [ ] Adicionar filtros, paginação e ordenação.
- [ ] Otimizar consultas e carregamento de relacionamentos.
- [ ] Definir histórico de alterações e rastreabilidade.

### Interface e geoinformação
- [ ] Separar frontend dos handlers HTML do backend.
- [ ] Implementar estados de carregamento, erro e ausência de dados.
- [ ] Adicionar filtros e controles de visualização no mapa.
- [ ] Documentar origem, precisão e atualização dos dados geográficos.

## Princípios de engenharia

- **Segurança desde o projeto:** autenticação, autorização, auditoria e proteção de dados devem orientar as decisões arquiteturais.
- **Monólito modular primeiro:** separar domínios e responsabilidades sem introduzir a complexidade prematura de microserviços.
- **Contratos explícitos:** schemas e endpoints previsíveis, validados e documentados.
- **Evolução rastreável:** migrações, testes, decisões arquiteturais e histórico de alterações versionados.
- **Dados fictícios no desenvolvimento:** nenhum dado operacional ou pessoal real deve ser usado em ambiente público de desenvolvimento.

---

<div align="center">

**Mandados Intel** · Projeto em desenvolvimento

<sub>Documentação revisada em dezembro de 2026.</sub>

</div>
