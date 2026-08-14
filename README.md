# AI Organization Engine

**A Dynamic AI Organization — not a collection of agents, but a living organizational entity**

## Description

The AI Organization Engine is a standalone, dynamic system that autonomously forms teams, conducts structured discussions, makes decisions, and delivers projects. Unlike static multi-agent systems, this engine acts as a living organization. It understands project objectives, discovers required capabilities, forms the minimum competent team from a vast universe of specialized roles, facilitates structured discussions to arrive at robust decisions, executes tasks, delivers outcomes, and learns from its experiences to improve future organizational performance.

## Architecture Diagram

```text
+-------------------------------------------------------------+
|                      User Interface (UI)                    |
|                (CLI, Web UI, API, WebSocket)                |
+-------------------------------------------------------------+
                              |
+-------------------------------------------------------------+
|                     Organization Core                       |
|   (Team Builder, Capability Engine, Workforce Optimizer)    |
+-------------------------------------------------------------+
                              |
+-------------------------------------------------------------+
|                        Intelligence                         |
|  (Discussion Engine, Task Executor, Role/Skill Catalogues)  |
+-------------------------------------------------------------+
                              |
+-------------------------------------------------------------+ <------+
|                         Foundation                          |        |
|  (Event Bus, LLM Providers, Storage - SQLite/PostgreSQL)    |        | Governance
+-------------------------------------------------------------+        | (Cross-Cutting)
                              |                                        |
+-------------------------------------------------------------+        |
|                     Organizational Memory                   |        |
|     (Episodic, Semantic, Procedural, Strategic, etc.)       |        |
+-------------------------------------------------------------+ <------+
```

## Key Features

- **Dynamic Role Universe**: 72+ initial specialized roles organized by department, growing organically as the organization learns.
- **Skill Universe**: 150+ granular skills linked to specific capabilities and roles.
- **Capability Engine**: Maps project objectives -> required capabilities -> roles -> minimum competent team.
- **Workforce Optimization**: Ensures the team is highly capable but not bloated, focusing on the minimum required competence.
- **Discussion Engine**: 4-phase structured protocol (Propose -> Challenge -> Review -> Decide) to ensure robust decision-making.
- **5-Type Authority Model**: Organizational, Domain, Veto/Control, Approval, and Accountability authority matrices.
- **7-Type Organizational Memory**: Long-term learning across projects (Episodic, Semantic, Procedural, Strategic, Cultural, Relational, Feedback).
- **LLM-Agnostic**: Supports OpenAI, Anthropic, Google Gemini, Ollama, and Mock providers via a clean abstraction layer.
- **Event-Driven Architecture**: Fully reactive event bus for seamless inter-component communication and auditability.
- **Flexible Storage**: Abstracted persistence supporting SQLite for local use and PostgreSQL for production.

## Quick Start

```bash
# Clone and install dependencies
pip install -e .

# Configure environment
cp .env.example .env

# Seed the initial organization data (Roles, Skills, Departments)
ai-org seed

# Run a project
ai-org run "Build a REST API for a todo app"
```

### API Server

Start the REST and WebSocket API server:

```bash
ai-org serve --port 8000
```

## Project Flow

```text
USER -> [Organization Engine]
             |
             v
[Capability Analysis]   <-- What do we need to build?
             |
             v
[Role Discovery]        <-- Who can do this?
             |
             v
[Workforce Optimization]<-- What is the minimum competent team?
             |
             v
[Team Formation]        <-- Assemble the agents
             |
             v
[Discussion Protocol]   <-- 4 Phases: Propose, Challenge, Review, Decide
             |
             v
[Task Decomposition]    <-- Break down the work
             |
             v
[Execution]             <-- Do the work
             |
             v
[Review & Approval]     <-- Ensure quality and compliance
             |
             v
[Delivery]              <-- Give it to the USER
             |
             v
[Memory & Learning]     <-- Store outcomes and learn for next time
             |
             v
[Better Organization]   <-- Continuous Improvement
```

## Role Universe

| Department | Roles Count | Example Roles |
| :--- | :--- | :--- |
| **Executive** | 3 | CEO, COO, CTO |
| **Engineering** | 25 | Senior Backend Engineer, DevOps Engineer, QA Tester |
| **Product** | 8 | Product Manager, UX Researcher, Technical Writer |
| **Security** | 5 | CISO, Application Security Specialist |
| **Data** | 6 | Data Scientist, Database Administrator |
| **Marketing** | 10 | SEO Specialist, Technical Evangelist |
| **Legal/Compliance** | 5 | Legal Counsel, Compliance Officer |
| **Operations** | 10 | Agile Coach, HR Specialist |

*See [docs/ROLE_CATALOGUE.md](docs/ROLE_CATALOGUE.md) for full details.*

## Discussion Protocol

The Engine avoids chaotic multi-agent chatter by enforcing a strict 4-phase discussion protocol:
1. **Propose**: A role (often Product Manager or Architect) proposes a solution.
2. **Challenge**: Domain experts challenge specific parts of the proposal based on their expertise.
3. **Review**: The proposer synthesizes the challenges and updates the proposal.
4. **Decide**: The final proposal is voted on or approved by the authorized role.

*See [docs/DISCUSSION_PROTOCOL.md](docs/DISCUSSION_PROTOCOL.md) for full details.*

## Authority Model

Authority is not just hierarchical. The engine uses a 5-type model:
- **Organizational**: Traditional hierarchy (e.g., CEO over PM).
- **Domain**: Technical expertise (e.g., Lead DB Architect over CEO on database choices).
- **Veto/Control**: Security and Compliance can stop any action.
- **Approval**: Required sign-offs for specific deliverables.
- **Accountability**: Who owns the final result.

*See [docs/AUTHORITY_MODEL.md](docs/AUTHORITY_MODEL.md) for full details.*

## Memory System

The organization learns over time. If the backend team struggles with a specific framework in Project A, the memory system ensures they apply those learnings in Project B. The 7 memory types cover Episodic (events), Semantic (facts), Procedural (how-tos), Strategic (plans), Cultural (norms), Relational (who knows what), and Feedback (reviews).

*See [docs/MEMORY_SYSTEM.md](docs/MEMORY_SYSTEM.md) for full details.*

## Configuration

Set the following variables in your `.env` file:

```env
# LLM Provider Configuration
LLM_PROVIDER=openai
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GEMINI_API_KEY=your_key_here

# Storage
DATABASE_URL=sqlite:///./ai_org.db
# DATABASE_URL=postgresql://user:pass@localhost/ai_org

# API Server
API_HOST=0.0.0.0
API_PORT=8000

# Logging
LOG_LEVEL=INFO
```

## Tech Stack

- **Language**: Python 3.11+
- **Core Abstractions**: Dataclasses, Enums, ABCs
- **Database**: SQLAlchemy (ORM), SQLite/PostgreSQL
- **API**: FastAPI, Pydantic, Uvicorn
- **CLI**: Typer
- **LLM Integration**: Provider-agnostic wrappers using async HTTP clients (httpx)

## Product Ecosystem

```mermaid
mindmap
  root((AI Org Engine))
    Core System
      Team Builder
      Capability Engine
      Workforce Optimizer
    Intelligence
      Discussion Protocol
      Task Execution
      Decision Making
    Data Layer
      7-Type Memory
      Event Bus
      Role/Skill Catalogues
    Interfaces
      REST API
      WebSocket Stream
      CLI Interface
      Web UI Dashboard
```

## License

Proprietary License.
Copyright (c) 2024-2026 Wahyu Nur Iman. All rights reserved.
Part of the AEGIS Cognitive Runtime Platform.

See [LICENSE.md](LICENSE.md) for more details.
