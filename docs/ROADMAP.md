# GSI Research Roadmap
## Proposed sequence and acceptance criteria

Dates and funding are not assumed; priorities may change after measurements.

## Milestone 0 — Repository and development baseline
- Review existing scaffold and correct policy/test design.
- Establish Python version, dependency locking and repeatable setup.
- Run tests locally and in CI; fix all failures.
- Add contribution, security-reporting and licence documentation.

**Exit:** clean clone installs and tests reproducibly; no unverified test claims.

## Milestone 1 — Local research workbench
- FastAPI application with health endpoint.
- Provider-neutral model interface and mock provider.
- Optional local model adapter.
- SQLite experiment and conversation metadata.
- Structured logs and request IDs.
- Configuration validation and secret redaction.

**Exit:** one request passes through UI/API to a mock or local model; logs and errors are traceable.

## Milestone 2 — Research and evaluation
- Experiment records and dataset/model provenance.
- Repeatable benchmark runner.
- Baseline comparison report for selected models.
- Retrieval prototype with source citations.
- Regression suite for tool permissions and unsafe operations.

**Exit:** at least one experiment is repeatable and results can be independently inspected.

## Milestone 3 — Memory and bounded agents
- Explicit memory records with provenance and correction/deletion.
- Tool registry with typed schemas and least-privilege grants.
- Timeouts, rate limits, budgets and approval gates.
- Human approval for external or destructive actions.

**Exit:** agent tasks are bounded, auditable and denied when permissions are absent.

## Milestone 4 — Deployable single-node service
- Containerised services and deployment documentation.
- PostgreSQL migration path.
- TLS, MFA-capable identity, encrypted backups and restore test.
- Monitoring and dependency/security scanning.

**Exit:** deploy on a server selected by the project owner, with verified restore and security checks.

## Milestone 5 — Compute-backed research
- Benchmark real workloads on candidate hardware.
- Compare local workstation, hosted GPU credits and dedicated server options.
- Run a small fine-tuning or inference-optimisation experiment.
- Publish cost/performance and energy measurements.

**Exit:** hardware request is justified by measured bottlenecks and a costed proposal.

## Milestone 6 — Multi-node research programme
Only if workloads justify it:
- Job scheduling, distributed training/inference, shared storage and cluster observability.
- Capacity planning, security operations and disaster recovery.
- Recruit or collaborate with qualified researchers and infrastructure engineers.

**Exit:** independently reviewed architecture, operational runbooks, reproducible results and funded maintenance plan.

## Always-on quality gates
- No hidden access or unauthorised compute.
- No secrets committed to source control.
- No model or dataset without provenance/licence review.
- No capability claim without reproducible evaluation.
- No consequential external action without required approval.
- Every infrastructure dependency has a documented replacement or an explicit reason it cannot yet be replaced.
