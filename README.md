# GSI — God's Super Intelligence

GSI is an experimental, modular AI assistant platform focused on useful capability, transparent operation, measurable improvement, and owner-controlled permissions.

## Project principles

- **Human authority:** the project owner approves consequential actions.
- **Transparency:** actions and outcomes are recorded in an audit log.
- **Modularity:** model providers, memory, research, and execution are replaceable components.
- **Evidence over claims:** capabilities are demonstrated with repeatable tests.
- **Least privilege:** components receive only the access they need.

GSI is a software project, not a claim that artificial general or superintelligence has been achieved.

## Initial milestone

The first version provides:
- a small Python core and task interface;
- a permission policy with deny-by-default behavior for unapproved actions;
- append-only JSON Lines audit events;
- a test suite using only the Python standard library;
- configuration through environment variables.

## Requirements

- Python 3.11 or newer
- Git

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
gsi/
  __init__.py
  core.py
  security/
    __init__.py
    policy.py
  observability/
    __init__.py
    audit.py
tests/
  test_policy.py
  test_audit.py
.env.example
.gitignore
pyproject.toml
```

## Safety and credentials

Never commit API keys, passwords, tokens, private documents, or personal data. Copy `.env.example` to `.env` locally and keep `.env` out of Git. Start with read-only integrations. Add write or execution capabilities only behind explicit approval and tests.

## Roadmap

1. Foundation: core, policy, audit, tests.
2. Model adapters: local and hosted model interfaces.
3. Memory: local persistent storage and retrieval.
4. Research: source-aware retrieval and citation tracking.
5. Evaluation: repeatable task benchmarks and regression tests.
6. Approved tools: sandboxed execution and human confirmation.
7. Operations: backups, monitoring, and deployment hardening.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the initial design, [DEPLOYMENT_BLUEPRINT.md](DEPLOYMENT_BLUEPRINT.md) for a deployment plan, [docs/RESEARCH_ARCHITECTURE.md](docs/RESEARCH_ARCHITECTURE.md) for the zero-capital research architecture, [docs/ROADMAP.md](docs/ROADMAP.md) for milestones, and [docs/FUNDING_READINESS.md](docs/FUNDING_READINESS.md) for the funding and governance plan. These are plans and documentation only; no server, GPU, cloud resource, grant, or funding has been secured or provisioned.
