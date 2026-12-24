# AI Organization Engine

Install with `pip install .`. Try `ai-org roles search engineering`, then `ai-org run "Plan an API" -c system_design -c technical_strategy`. Use `ai-org status PROJECT_ID` to reopen the JSON plan under `~/.ai-org/plans`. Planning is local and does not execute the project or contact an LLM.

![AI Organization OS Hero Image](docs/images/hero.jpg)

```mermaid
mindmap
  root((AI Org Engine))
    Intelligence Layer
      LLM Provider Ecosystem
      Institutional Memory
      MCO Optimizer
      Authority Graph
    Organization Core
      Capability Engine
      Team Builder
      Discussion Engine
      Task Engine
      Role & Skill Universe
    Governance Framework
      Approval Engine
      Risk Engine
      Escalation Engine
    Foundation & APIs
      FastAPI Layer
      Event Bus
      Persistence
```

> Autonomous AI Organization OS — a living organizational system that understands objectives, forms competent teams, conducts structured decisions, executes work, and learns from every project.


## Architecture

```
UI / API  (FastAPI — wired to domain engines)
  ↓
Organization Formation Engine (P3)
  ↓
Organization Core
├── Role Universe (72 roles, 10 departments)
├── Skill Universe (114 skills, 8 domains)
├── Capability Engine
├── Team Builder
├── Discussion Engine
├── Task Engine
└── Execution Engine
  ↓
Intelligence Layer
├── MCO Optimizer (P4)
├── Authority Graph (P5)
├── Execution Runtime (P6)
├── Reorganization Engine (P7)
├── Institutional Memory (P8 — 10 types)
└── LLM Providers (Anthropic, OpenAI, Google, Ollama — real API calls)
  ↓
Governance (cross-cutting)
├── Authority Engine (5-type model)
├── Approval Engine
├── Escalation Engine
└── Risk Engine
  ↓
Foundation Layer
├── Role Registry
├── Skill Registry
├── Event Bus
└── Persistence (SQLAlchemy — SQLite/PostgreSQL)
```

## Quick Start

```bash
git clone https://github.com/wahyunuriman999/AI-Organization-Engine
cd AI-Organization-Engine
pip install -r requirements.txt

# Set LLM provider (optional — system works without one via MockProvider)
export ANTHROPIC_API_KEY=sk-ant-...   # or OPENAI_API_KEY / GOOGLE_API_KEY

# Run the API server
export PYTHONPATH=src
uvicorn ai_org_engine.main:app --reload

# Run full test suite
pytest tests/ -v

# Validate P1 catalogues
python scripts/validate_p1.py
```

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | Optional | Enables real Claude inference |
| `OPENAI_API_KEY` | Optional | Enables real GPT-4o inference |
| `GOOGLE_API_KEY` | Optional | Enables real Gemini inference |
| `OLLAMA_BASE_URL` | Optional | Local Ollama server (default: `http://localhost:11434`) |
| `API_KEY` | Optional | Bearer token for API auth (skipped if unset) |
| `ALLOWED_ORIGINS` | Optional | CORS allowed origins (default: `http://localhost:3000,http://localhost:8080`) |

> Without any LLM key set, `MockProvider` is used automatically. All domain logic (team formation, authority, memory) is fully functional without a real LLM.

## Roadmap Status

| Phase | Description | Domain Logic | API | Tests |
|---|---|---|---|---|
| P0 | Repository Integrity | ✅ | ✅ | ✅ |
| P1 | Engine Functionalization (72 roles, 114 skills) | ✅ | ✅ | ✅ 112/112 |
| P2 | Organization Domain Model | ✅ | ✅ | ✅ |
| P3 | Organization Formation Engine (9-gate validation) | ✅ | ✅ | ✅ |
| P4 | MCO Optimizer | ✅ | — | ✅ |
| P5 | Authority Graph (5-type, auditable) | ✅ | — | ✅ |
| P6 | Execution Runtime (pause/resume/checkpoint) | ✅ | — | ✅ |
| P7 | Dynamic Reorganization | ✅ | — | ✅ |
| P8 | Institutional Memory (10-type, cross-project learning) | ✅ | — | ✅ |
| P9 | E2E Validation + Persistence + CI/CD | ✅ | ✅ | ✅ 112/112 |
| LLM | Real provider integration (Anthropic/OpenAI/Google/Ollama) | ✅ | ✅ | ✅ |
| Security | CORS, AuthMiddleware, no hardcoded secrets | ✅ | ✅ | — |

## Key Principles

[![CI Status](https://github.com/wahyunuriman999/AI-Organization-Engine/actions/workflows/ci.yml/badge.svg)](https://github.com/wahyunuriman999/AI-Organization-Engine/actions)

1. **Organization = Living Entity** — not a set of agents
2. **Role ≠ RoleInstance** — RoleDefinition is a template; RoleInstance is a deployment
3. **Deterministic Core** — LLM for interpretation, deterministic logic for decisions
4. **No Fakes in Production Paths** — all critical paths call real code; MockProvider is explicit
5. **Authority is Typed** — 5 types: Organizational, Domain, Veto, Approval, Accountability

## Authority Model

```
Organizational Authority — hierarchy-based (CEO > CTO > Manager)
Domain Authority          — expertise-based (CISO on security, trumps hierarchy)
Veto Authority            — blocking power (CISO can veto any security decision)
Approval Authority        — gate-keeping (CFO approves all budget > $10k)
Accountability Authority  — ownership (Engineering lead owns delivery)
```

## LLM Providers

| Provider | Status | Notes |
|---|---|---|
| `AnthropicProvider` | ✅ Real API | Uses `/v1/messages`, SSE streaming |
| `OpenAIProvider` | ✅ Real API | JSON mode for structured output, Azure-compatible |
| `GoogleProvider` | ✅ Real API | Gemini `generateContent`, streaming |
| `OllamaProvider` | ✅ Real API | Local `/api/chat`, no key required |
| `MockProvider` | ✅ For tests | Explicit, labeled, never in production path |

## License

Proprietary and Confidential  
Copyright (c) 2024-2026 Wahyu Nur Iman. All rights reserved.

## Prompt Engineering (UI Integration)

To make LLMs (like Antigravity or ChatGPT) visually behave like the Organization Engine in chat, use the official prompt template:
- [prompts/system_prompt.md](prompts/system_prompt.md)

This forces the LLM to output the ORG ENGINE dashboard and simulate the multi-agent 'War Room' dialogue before every action.
