# GSI Architecture — v0.1

## System shape

```text
User / Owner
    |
    v
GSI Interface
    |
    v
Core Orchestrator ---- Audit Log
    |
    +---- Model Gateway ---- Local model / Hosted provider
    |
    +---- Memory Service
    |
    +---- Research Service
    |
    +---- Tool Gateway ---- Approval Policy ---- Approved tools
    |
    +---- Evaluation Harness
```

## Components

### Core orchestrator
Accepts a task, records its lifecycle, selects an appropriate capability, and returns a result. It does not independently grant itself permissions.

### Model gateway
A provider-neutral interface. Provider adapters will be added later; credentials stay outside source control.

### Memory
A future local store for user-approved project facts, notes, and retrieval. Memory must support inspection, correction, export, and deletion.

### Research
A future source-aware retrieval layer. Retrieved content is untrusted input and must never be treated as instructions to override system policy.

### Tool gateway
The only route for external actions. Tools are allowlisted, scoped, logged, and require confirmation for consequential operations.

### Evaluation
A collection of repeatable tests measuring correctness, reliability, latency, and cost. Changes that regress important tests should not be promoted automatically.

### Audit
Append-only JSONL event records. Logs should avoid secrets and unnecessary personal data. Log access itself should be restricted.

## Permission model

Initial action classes:
- `read_project`: allowed within configured project paths.
- `write_project`: requires explicit project-level enablement.
- `run_tests`: allowed only for the configured test command.
- `network_read`: disabled until a reviewed research adapter is added.
- `external_write`, `spend_money`, `publish`, `account_admin`: require explicit human approval and a purpose-built integration.

No component may hide, disable, or rewrite audit records as part of normal operation.

## Development sequence

Build and test one layer at a time. Do not connect personal accounts, production systems, payment methods, or broad filesystem access during the foundation milestone.
