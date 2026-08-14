# Memory System

For an AI Organization to truly function as an entity, it must learn and adapt over time. The AI Organization Engine utilizes a comprehensive 7-Type Memory System to persist knowledge across projects and interactions.

## The 7 Memory Types

### 1. Episodic Memory
- **What it is**: The chronological log of events and actions. "What happened."
- **Example**: "On Tuesday, the team formed to build a React app. The Backend engineer struggled with the database connection for 2 hours."
- **Usage**: Auditing, debugging, and providing context for recent actions.

### 2. Semantic Memory
- **What it is**: Factual knowledge and established truths about the environment or user preferences. "What is true."
- **Example**: "The user prefers PostgreSQL over MySQL." or "The standard corporate font is Roboto."
- **Usage**: Injected into system prompts to ensure agents follow established facts and preferences without needing to be re-told.

### 3. Procedural Memory
- **What it is**: Actionable "how-to" knowledge. Recipes for success. "How to do things."
- **Example**: "To deploy to the staging server, use this specific bash script with these flags."
- **Usage**: Retrieved by agents when they are assigned a task they have solved previously.

### 4. Strategic Memory
- **What it is**: High-level plans, goals, and architectural decisions. "Why we are doing things."
- **Example**: "We chose a microservices architecture because we anticipate high scale in Q3."
- **Usage**: Used by leadership agents (CEO, Architects) to maintain alignment over long-running projects.

### 5. Cultural Memory
- **What it is**: Organizational norms, rules of engagement, and tone. "How we behave."
- **Example**: "This organization prioritizes code quality and thorough testing over rapid, buggy releases."
- **Usage**: Influences the Governance Layer and shapes the evaluation criteria during the Discussion Review phase.

### 6. Relational Memory
- **What it is**: Knowledge about the capabilities, reliability, and past performance of specific agents or roles. "Who knows what."
- **Example**: "Agent-Alpha (Backend Engineer) is exceptionally fast at writing Python APIs but often misses edge cases."
- **Usage**: Used by the Team Builder and Workforce Optimizer to assemble better teams over time.

### 7. Feedback Memory
- **What it is**: Direct feedback from the human user or external systems. "How we did."
- **Example**: "The user rejected the last three UI designs because they were too cluttered."
- **Usage**: Triggers updates to Semantic and Procedural memory to prevent repeated mistakes.

## Cross-Project Influence

The memory system is persistent (via SQLite/PostgreSQL). When a new project starts, the Organization Core queries the Memory System. If the organization previously built a similar system, it retrieves the Procedural Memory (how they did it) and Feedback Memory (what went wrong last time) to give the new team a massive head start.
