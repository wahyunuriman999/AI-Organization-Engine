# Discussion Protocol

To prevent the common pitfall of multi-agent systems devolving into chaotic, circular conversations, the AI Organization Engine enforces a strict 4-Phase Discussion Protocol.

## The 4 Phases

### Phase 1: Propose
- **What**: An authorized role (usually a Product Manager, Architect, or Lead) puts forward an initial proposal, design document, or implementation plan.
- **Rules**: Only specific roles have the right to initiate a proposal for a given domain. The proposal must be formatted formally and include clear decision points.
- **Outcome**: A `PROPOSAL_SUBMITTED` event is fired.

### Phase 2: Challenge
- **What**: Other members of the assembled team review the proposal and can issue formal challenges.
- **Rules**: 
  - Challenges must be specific to a decision point.
  - Challenges are weighted by the challenger's **Domain Authority**. (e.g., A Security Engineer's challenge on an encryption choice carries more weight than a Frontend Developer's).
  - Veto roles (e.g., Security, Legal) can issue a hard block.
- **Outcome**: A collection of `CHALLENGE_RAISED` events attached to the proposal.

### Phase 3: Review
- **What**: The original proposer synthesizes the challenges.
- **Rules**: The proposer must address every valid challenge. They update the proposal, incorporating feedback or explicitly rejecting it with justification.
- **Outcome**: A `PROPOSAL_REVISED` event.

### Phase 4: Decision
- **What**: The revised proposal is put to a decision.
- **Rules**:
  - Based on the Authority Model, the decision is either made autocratically (by the Domain Lead) or via consensus.
  - If consensus fails or a Veto remains unresolved, the issue is escalated to the Organizational Authority (e.g., CEO or the Human User).
- **Outcome**: A `DECISION_MADE` event. Execution begins based on this decision.

## Example Discussion Flow

**Topic**: Database Choice for a Real-time Chat App
1. **Propose**: Backend Lead proposes PostgreSQL.
2. **Challenge**: DB Architect challenges, noting that for high-throughput real-time chat, Redis or Cassandra might be better suited for the messaging layer, keeping PostgreSQL for user data.
3. **Review**: Backend Lead reviews, agrees with the architectural split, and updates the proposal to use both PostgreSQL (users) and Redis (messages).
4. **Decide**: The proposal is formally accepted by the CTO role.

## Deadlock Handling

If Phase 3 and Phase 4 loop more than twice without resolution, the **Governance Layer** steps in. A `DEADLOCK_DETECTED` event is fired, and the engine automatically halts the agent debate. The decision is escalated up the chain of command, ultimately falling to the human User if the CEO agent cannot resolve it using policy guidelines.
