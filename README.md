# AI Organization Engine

> Autonomous AI Organization OS — a living organizational system that understands objectives, forms competent teams, conducts structured decisions, executes work, and learns from every project.

## Architecture

```
UI / API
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
└── LLM Provider abstraction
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
└── Persistence (SQLite/PostgreSQL)
```

## Quick Start

```bash
git clone https://github.com/wahyunuriman999/AI-Organization-Engine
cd AI-Organization-Engine
pip install -r requirements.txt

# Validate P1 (catalogues + engines)
$env:PYTHONPATH="src"
python scripts/validate_p1.py

# Run full test suite
python -m pytest tests/ -v
```

## P1-P9 Roadmap Status

| Phase | Description | Status |
|---|---|---|
| P0 | Repository Integrity | ✅ Complete |
| P1 | Engine Functionalization (72 roles, 114 skills, 35/35 tests) | ✅ Complete |
| P2 | Organization Domain Model | ✅ Complete |
| P3 | Organization Formation Engine | ✅ Complete |
| P4 | MCO Optimizer | ✅ Complete |
| P5 | Authority Graph | ✅ Complete |
| P6 | Execution Runtime (pause/resume) | ✅ Complete |
| P7 | Dynamic Reorganization | ✅ Complete |
| P8 | Institutional Memory (10-type) | ✅ Complete |
| P9 | E2E Validation + README | ✅ Complete |

## Key Principles

1. **Organization = Living Entity** — not a set of agents
2. **Role ≠ RoleInstance** — RoleDefinition is a template; RoleInstance is a deployment
3. **Deterministic Core** — LLM for interpretation, deterministic logic for decisions
4. **Zero Placeholder Tolerance** — all outputs are real domain objects
5. **Authority is Typed** — 5 types: Organizational, Domain, Veto, Approval, Accountability

## Authority Model

```
Organizational Authority — hierarchy-based (CEO > CTO > Manager)
Domain Authority — expertise-based (CISO on security, trumps hierarchy)
Veto Authority — blocking power (CISO can veto any security decision, CEO cannot override)
Approval Authority — gate-keeping (CFO approves all budget > $10k)
Accountability Authority — ownership (Engineering lead owns delivery)
```

## License

Proprietary and Confidential  
Copyright (c) 2024-2026 Wahyu Nur Iman. All rights reserved.
