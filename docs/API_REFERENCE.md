# API Reference

The AI Organization Engine provides a robust REST API for integrating the organization into external tools, workflows, or custom UI dashboards.

## Base URL
`http://localhost:8000/api/v1`

## Authentication
Currently, the API utilizes a simple Bearer token approach.
Header: `Authorization: Bearer <YOUR_API_TOKEN>`

---

## Endpoints

### 1. Organization Management

#### `GET /organization/status`
Returns the current health and status of the AI Organization.
**Response**:
```json
{
  "status": "online",
  "active_projects": 2,
  "idle_agents": 45,
  "active_agents": 7
}
```

#### `GET /organization/roles`
Retrieves the full catalogue of available roles.

### 2. Project Lifecycle

#### `POST /projects`
Initialize a new project and spin up a team.
**Request**:
```json
{
  "title": "Todo API",
  "objective": "Build a REST API for a todo app using FastAPI and SQLite.",
  "constraints": ["Must include unit tests", "PEP8 compliant"]
}
```
**Response**:
```json
{
  "project_id": "proj_12345",
  "status": "initializing"
}
```

#### `GET /projects/{project_id}`
Get the current status, active team members, and recent events for a project.

#### `POST /projects/{project_id}/approve`
Provide human approval for a pending stage-gate.
**Request**:
```json
{
  "decision": "approved",
  "feedback": "Looks good, proceed to deployment."
}
```

### 3. Events & Observability

#### `GET /events/stream` (WebSocket)
Connect to a real-time stream of organizational events. Useful for building live dashboards of the agents working, debating, and executing.

#### `GET /projects/{project_id}/events`
Retrieve the historical audit log of events for a specific project.

### 4. Memory Management

#### `GET /memory`
Search the organization's memory banks.
**Query Parameters**: `type=semantic`, `query=database preferences`

#### `POST /memory`
Explicitly inject a new memory or rule into the organization.
**Request**:
```json
{
  "type": "strategic",
  "content": "All new web projects must prioritize accessibility (WCAG AA)."
}
```
