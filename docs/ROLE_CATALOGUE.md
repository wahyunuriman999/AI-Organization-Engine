# Role Catalogue

The AI Organization Engine is populated by a dynamic universe of 72+ roles, structured across standard organizational departments. Each role possesses specific capabilities and operates under defined authority levels.

## Department Hierarchy

```text
[Executive]
    |-- CEO
    |-- CTO
    |-- COO
    |
    |-- [Engineering]
    |       |-- Engineering Manager
    |       |-- Senior Backend Engineer
    |       |-- Frontend Developer
    |       |-- Database Architect
    |       |-- DevOps Engineer
    |       `-- QA Tester
    |
    |-- [Product]
    |       |-- Product Manager
    |       |-- UX Researcher
    |       |-- UI Designer
    |       `-- Technical Writer
    |
    |-- [Security]
    |       |-- CISO
    |       |-- AppSec Engineer
    |       `-- Penetration Tester
    |
    `-- [Data]
            |-- Chief Data Officer
            |-- Data Scientist
            `-- Data Engineer
```

*(Note: This is an abbreviated diagram. The full catalogue contains 72+ roles across 8 departments.)*

## Example Role Profiles

### 1. Chief Executive Officer (CEO)
- **Level**: Executive (L8)
- **Key Capabilities**: Strategic alignment, ultimate dispute resolution, resource allocation.
- **Authority Type**: Organizational (Ultimate), Approval (Final Project Sign-off).
- **Reports To**: User / Board (Human).

### 2. Product Manager
- **Level**: Management (L5)
- **Key Capabilities**: Requirements gathering, user story creation, prioritization, product vision.
- **Authority Type**: Domain (Product), Accountability (Delivery).
- **Reports To**: CPO / CEO.

### 3. Senior Backend Engineer
- **Level**: Senior Individual Contributor (L4)
- **Key Capabilities**: API design, server-side logic, database schema implementation, system performance.
- **Authority Type**: Domain (Backend Tech).
- **Reports To**: Engineering Manager.

### 4. Database Architect
- **Level**: Principal / Architect (L6)
- **Key Capabilities**: Data modeling, storage optimization, scalability planning.
- **Authority Type**: Domain (Data Layer - overrides general engineering on DB matters).
- **Reports To**: CTO.

### 5. Application Security Specialist
- **Level**: Mid/Senior (L4)
- **Key Capabilities**: Vulnerability scanning, threat modeling, code review for security flaws.
- **Authority Type**: Veto/Control (Can block releases due to critical vulnerabilities).
- **Reports To**: CISO.

## Role Dynamics

Roles are not statically assigned to every project. The **Workforce Optimizer** selects only the roles necessary for a given project. For a simple script, the team might just be a `Product Manager` and a `Backend Engineer`. For a complex platform, the team will expand to include `Architects`, `QA Testers`, and `Security Specialists`.
