# Event Catalogue

The AI Organization Engine is built on an Event-Driven Architecture. Every significant action, state change, or communication is modeled as an Event, routed through the central Event Bus.

## Event Categories

### 1. Project & Lifecycle Events
- `PROJECT_INITIALIZED`: Fired when a new user request is received.
- `TEAM_FORMED`: Fired when the Team Builder finalizes the agent roster.
- `PROJECT_COMPLETED`: Fired when the final deliverable is approved.
- `PROJECT_FAILED`: Fired if the project is aborted due to unresolvable errors.

### 2. Discussion & Decision Events
- `PROPOSAL_SUBMITTED`: A role submits a plan for review.
- `CHALLENGE_RAISED`: A domain expert challenges part of a proposal.
- `PROPOSAL_REVISED`: The proposer updates the plan based on feedback.
- `DECISION_MADE`: The final plan is approved.
- `DEADLOCK_DETECTED`: The discussion has looped without resolution.

### 3. Execution Events
- `TASK_ASSIGNED`: Work is routed to a specific agent.
- `TASK_STARTED`: The agent begins execution.
- `TOOL_CALLED`: An agent attempts to use a capability (e.g., file read, web search).
- `TASK_COMPLETED`: The agent finishes the assigned work.
- `TASK_FAILED`: The agent encounters an error.

### 4. Governance & Authority Events
- `PERMISSION_DENIED`: An agent attempted an unauthorized action.
- `ESCALATION_TRIGGERED`: An issue is pushed up the chain of command.
- `USER_APPROVAL_REQUIRED`: The system halts, awaiting human input.
- `USER_APPROVAL_GRANTED` / `USER_APPROVAL_REJECTED`: Human responds.

### 5. Memory Events
- `MEMORY_STORED`: A new learning is persisted to the database.
- `MEMORY_RETRIEVED`: Context is injected into an agent's working memory.

## Event Flow Example

```text
Time  | Source              | Event Type               | Payload / Details
------|---------------------|--------------------------|-----------------------------------------
00:01 | User API            | PROJECT_INITIALIZED      | "Build a simple Python CLI tool"
00:02 | Capability Engine   | CAPABILITIES_MAPPED      | Requires: Python, CLI Design
00:03 | Team Builder        | TEAM_FORMED              | [PM, Python Dev, QA]
00:04 | PM Agent            | TASK_ASSIGNED            | "Design CLI arguments" -> Python Dev
00:06 | Python Dev Agent    | TOOL_CALLED              | write_to_file(main.py)
00:07 | Python Dev Agent    | TASK_COMPLETED           | "Code written"
00:08 | QA Agent            | TASK_STARTED             | "Reviewing code"
```

## Event Persistence

All events are strictly typed using Pydantic models and are persisted to the database. This allows the system to reconstruct the exact state of the organization at any point in time, enabling powerful debugging, auditing, and organizational learning.
