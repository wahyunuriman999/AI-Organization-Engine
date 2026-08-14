# Architecture

The AI Organization Engine is built on a 5-layer architecture designed for modularity, scalability, and clarity of concern. It operates as an event-driven system where organizational units (sub-agents) communicate through a central nervous system (Event Bus).

## The 5-Layer Breakdown

1. **User Interface (UI) Layer**
   - **Responsibilities**: External interaction, command issuance, status visualization.
   - **Components**: CLI (Typer), REST API (FastAPI), WebSockets for real-time streaming, future Web UI Dashboard.

2. **Organization Core Layer**
   - **Responsibilities**: Macro-level organizational management.
   - **Components**: 
     - **Team Builder**: Assembles teams based on project requirements.
     - **Capability Engine**: Translates natural language requirements into concrete technical/business capabilities.
     - **Workforce Optimizer**: Trims teams down to the *minimum competent team* to avoid bloat and reduce communication overhead.

3. **Intelligence Layer**
   - **Responsibilities**: Execution, cognition, and structured interaction.
   - **Components**:
     - **Discussion Engine**: Orchestrates the 4-phase discussion protocol.
     - **Task Executor**: Routes actual work to specialized agents and tracks completion.
     - **Role/Skill Catalogues**: The static definitions of what capabilities the system possesses.

4. **Governance Layer (Cross-Cutting)**
   - **Responsibilities**: Ensuring compliance, enforcing limits, resolving deadlocks.
   - **Components**:
     - **Authority Manager**: Resolves conflicts using the 5-Type Authority Model.
     - **Compliance Monitor**: Audits actions against constraints.

5. **Foundation Layer**
   - **Responsibilities**: Data persistence, event routing, external integrations.
   - **Components**:
     - **Event Bus**: The asynchronous backbone for all inter-agent and system communication.
     - **LLM Providers**: Abstractions over OpenAI, Anthropic, Gemini, etc.
     - **Storage**: SQLAlchemy wrappers around SQLite (local) and PostgreSQL (production) for persisting state, memory, and logs.

## Component Interactions

- When a new project is submitted via the **UI Layer**, the **Organization Core** analyzes it using the Capability Engine.
- The Organization Core queries the **Role/Skill Catalogues** in the **Intelligence Layer** to find matching profiles.
- Once the team is formed, control passes to the **Intelligence Layer** where the Discussion Engine coordinates the workflow.
- All actions emit events to the **Event Bus** in the **Foundation Layer**.
- The **Governance Layer** continuously monitors the Event Bus to enforce authority boundaries and compliance.

## Data Flow Diagram

```text
[Client] ---> (REST/CLI) ---> [Project Endpoint]
                                     |
                                     v
                          [Capability Engine]
                                     | (Outputs Required Capabilities)
                                     v
                          [Team Builder] <-----> [Role & Skill Database]
                                     |
                                     v (Instantiates Agent Team)
                          [Discussion Engine]
                                     |
            +------------------------+------------------------+
            |                        |                        |
            v                        v                        v
       (Agent 1)                (Agent 2)                (Agent N)
            |                        |                        |
            +------------------------+------------------------+
                                     | (Emits Discussion/Execution Events)
                                     v
                               [Event Bus]
                                     |
            +------------------------+------------------------+
            |                        |                        |
            v                        v                        v
     [Governance Layer]       [Memory System]         [Task Executor]
   (Enforces Authority)     (Stores Learnings)       (Performs Work)
```

## Technology Choices & Rationale

- **Python 3.11+**: Chosen for its robust AI/ML ecosystem, strong typing features (`dataclasses`, `typing`), and async capabilities.
- **FastAPI / Uvicorn**: High-performance asynchronous API framework that naturally supports WebSockets.
- **SQLAlchemy 2.0**: The industry standard for Python ORMs, allowing seamless switching between SQLite for local development and PostgreSQL for production.
- **Pydantic**: Essential for strictly validating inputs, outputs, and configuration across the system.
- **httpx**: Replaces `requests` for modern, asynchronous HTTP calls to LLM providers.
