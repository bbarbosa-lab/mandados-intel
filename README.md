# Mandados Intel

Sistema de inteligência e gestão de mandados de prisão.

**Stack:** FastAPI · PostgreSQL · Redis · Docker Compose · HTML/JS (MPA)

## Objetivo

Permitir o cadastro, gestão e visualização operacional de mandados de prisão, com base em endereços cadastrados, suporte a equipes de captura e informações de inteligência regional.

## Como rodar localmente

```bash
git clone https://github.com/bbarbosa-lab/mandados-intel.git
cd mandados-intel
cp .env.example .env
docker compose up --build
```

Acesse: http://localhost:8000

## Estrutura inicial

- Autenticação segura (argon2id + sessões Redis + rate limit + lockout)
- Docker Compose com app + Postgres + Redis
- Base pronta para modelos de Mandado, Pessoa e Endereço

## Segurança

Aplica princípios do framework Secure Development Threat Intel (threat-informed design):
- Proteção contra brute force e credential stuffing
- Sessões server-side com regeneração
- Respostas uniformes (anti-enumeração)
- Auditoria de eventos de autenticação

---

Em desenvolvimento. MVP inicial focado em autenticação e estrutura.
