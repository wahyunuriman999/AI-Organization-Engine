# Skill Catalogue

The AI Organization Engine maps tasks to over 150+ granular skills. Skills are atomic capabilities that are bound to specific Roles.

## Skill Taxonomy Tree

```text
[Software Engineering]
    |-- Backend Development
    |   |-- Python (FastAPI, Django)
    |   |-- Node.js
    |   |-- Go
    |   `-- API Design (REST, GraphQL)
    |
    |-- Frontend Development
    |   |-- React
    |   |-- Vue
    |   |-- HTML/CSS
    |   `-- WebAssembly
    |
    |-- Database Management
    |   |-- Relational (PostgreSQL, MySQL)
    |   |-- NoSQL (MongoDB, Redis)
    |   `-- Data Modeling
    |
    `-- DevOps & Infrastructure
        |-- Docker / Containerization
        |-- Kubernetes
        |-- CI/CD Pipelines
        `-- Cloud Platforms (AWS, GCP)

[Product & Design]
    |-- Requirements Engineering
    |-- User Research
    |-- Wireframing
    `-- Technical Writing

[Security & Compliance]
    |-- Threat Modeling
    |-- Penetration Testing
    |-- Code Auditing
    `-- Compliance (GDPR, HIPAA)
```

## Capability Mappings

When the system receives a project prompt like *"Build a highly secure, scalable user authentication API in Python"*, the **Capability Engine** breaks this down and maps it to skills:

1. **"highly secure"** -> Maps to `Security & Compliance -> Code Auditing`, `Security & Compliance -> Threat Modeling`.
2. **"scalable"** -> Maps to `DevOps & Infrastructure -> Containerization`, `Database Management -> Relational`.
3. **"user authentication API"** -> Maps to `Software Engineering -> API Design`.
4. **"in Python"** -> Maps to `Software Engineering -> Backend Development -> Python`.

The system then aggregates these required skills, queries the Role Catalogue, and constructs a team that collectively possesses all these skills.
