# GSI Research Architecture
## Zero-capital start, funding-ready design

**Status:** Proposed architecture; not deployed.  
**Initial target:** AI research platform and reproducible research laboratory.  
**Initial capital:** ₹0 for new hardware and paid infrastructure.

## 1. Mission

Build an independent, modular AI research platform that starts on an existing computer and can later migrate to GSI-controlled servers and GPU clusters without rewriting its core.

Principles:
- Open standards and replaceable components; avoid dependence on one cloud, model vendor, GPU vendor, or identity provider.
- Project owner controls accounts, credentials, source code, datasets, model artefacts and deployment decisions.
- No unauthorised compute, hidden access, covert persistence, or unapproved use of third-party systems.
- Reproducibility: version code, datasets, model identifiers, configurations, evaluation sets and results.
- Least privilege, explicit approvals for consequential actions, audit logs and tested backups.
- Research claims require measured evidence. This platform is not itself evidence of AGI or ASI.

## 2. Zero-capital profile

The first installation is a local development environment, not a public production service.

Use existing equipment only:
- Existing Windows workstation/laptop as the operator workstation.
- Python virtual environment and Git.
- FastAPI for the backend.
- SQLite for initial metadata; migrate to PostgreSQL when multi-user/server deployment is justified.
- Local filesystem for small datasets and artefacts, with checksums and provenance.
- CPU inference with a small compatible open model if the machine permits; otherwise use a mock provider and small public benchmark tasks.
- Optional free compute only where access is explicitly granted and research use complies with provider terms. Never make the architecture depend on free-tier availability.

No server, domain, GPU, paid API or public uptime is assumed. If the computer is switched off, the local instance is unavailable. Remote availability requires later authorised hosting or owned always-on hardware.

## 3. Logical architecture

### User and application layer
- Web UI: lightweight React/TypeScript client, or a simple server-rendered UI for the first milestone.
- API: Python FastAPI.
- Authentication: local development account initially; OIDC-compatible interface for future identity-provider replacement. Google sign-in may be an optional bridge, never the canonical identity database.
- Authorisation: GSI backend owns roles and permissions.
- Request IDs and correlation IDs flow through logs.

### Orchestration layer
- Task router selects a model/provider based on capability, context, latency, local availability and policy.
- Tool registry declares each tool's schema, permissions and approval requirements.
- Agent runtime uses bounded tasks, timeouts, budgets and explicit permissions.
- Human approval is required before external messages, purchases, account changes, destructive operations or public publication.
- No unrestricted shell, browser, filesystem or network access for agents.

### Model layer
Define a provider-neutral interface:
- generate(): text generation.
- embed(): embeddings.
- health(): runtime availability.
- metadata(): model name, version, licence, quantisation, context size and hardware requirements.

Initial adapters:
- Local inference via llama.cpp or Ollama, subject to model compatibility and available memory.
- Optional vLLM adapter in a later Linux/GPU deployment.
- Mock adapter for automated tests.
- External APIs only as optional configured providers; never required for core operation.

Model selection requires licence review, model-card review, evaluation and hardware-fit testing. Open weights do not automatically mean unrestricted commercial use or open training data.

### Knowledge and memory layer
- Start with SQLite and ordinary files.
- Add PostgreSQL for multi-user transactional data.
- Add pgvector or another replaceable vector index only when retrieval evaluation demonstrates value.
- Keep source documents, extracted text, metadata, citations, access controls and deletion lineage.
- Distinguish user-provided facts, retrieved documents, generated summaries and hypotheses.
- Memory updates should be inspectable, attributable, correctable and deletable under a documented retention policy.

### Research and evaluation layer
- Experiment registry: objective, hypothesis, code commit, dataset version, model/version, configuration, hardware, cost, metrics and result.
- Dataset catalogue: source, licence, usage restrictions, collection date, transformations and checksum.
- Evaluation harness: unit/regression tests, task benchmarks, factuality checks, retrieval quality, latency, token usage and failure analysis.
- Record baselines before claiming improvement.
- Retain negative results and limitations; do not cherry-pick benchmarks.

### Operations and security layer
- Structured logs with correlation IDs; redact secrets and sensitive content.
- Audit events for authentication, permissions, tool execution, approvals and data export/deletion.
- Configuration through environment variables; never commit secrets.
- Backups must be tested by restoration.
- Dependency pinning, vulnerability scanning, software bill of materials and licence review before releases.
- Introduce containers and Docker Compose for reproducible deployment; defer Kubernetes until scale requires it.

## 4. Deployment evolution

**Profile 0 — Local research workstation:** FastAPI, local UI, SQLite, local files and mock/local model adapter. Runs on the existing machine; no uptime guarantee.

**Profile 1 — Single GSI-controlled server:** Linux server, containers, reverse proxy, TLS, PostgreSQL, encrypted backups, monitoring and remote access protected by MFA and VPN. Minimise public exposure.

**Profile 2 — GPU research node:** GPU(s), measured power/cooling requirements, local model storage, inference server, job queue, experiment tracking and resource quotas. Select hardware only after workload benchmarks.

**Profile 3 — Multi-node research cluster:** Scheduler, high-speed interconnect where justified, shared storage, identity/access management, observability, backup/restore, capacity planning and incident response.

Keep the application deployable on one machine at every stage. Do not design for a cluster before a demonstrated workload exists.

## 5. Hardware strategy

Do not buy hardware based on headline model parameter counts. First benchmark:
1. Target model and quantisation.
2. Peak memory requirement, including context/KV cache.
3. Tokens per second and concurrency.
4. Fine-tuning versus inference workload.
5. Storage capacity and dataset growth.
6. Power, cooling, noise, physical security and internet requirements.

A CPU-only machine can support software development, small-model experiments, data preparation, evaluation and orchestration. It cannot provide frontier-scale model training. GPU acquisition is a later evidence-based decision.

## 6. Initial research programme

1. Compare selected open-weight models on defined tasks.
2. Build retrieval-augmented generation with traceable sources.
3. Evaluate long-term memory provenance, correction and deletion.
4. Measure tool-use reliability under least-privilege permissions.
5. Run small fine-tuning experiments on lawful, documented datasets.
6. Build multilingual evaluation, including Indian languages, using suitable licensed or consented material.
7. Measure quantisation, caching, batching and cost/energy per successful task.

Each workstream needs a research question, baseline, dataset/licence record, evaluation protocol and reproducible report.

## 7. What zero capital can and cannot achieve

Can begin now: architecture, code, tests, documentation, experiment design, small local inference if hardware permits, and evaluation using small public datasets or mock providers.

Cannot responsibly promise at ₹0: continuous public hosting, frontier-scale pre-training, large GPU fine-tuning, large-scale crawling/video delivery, a private data centre, independent power or independent telecom infrastructure.

Free tiers and grants are opportunities, not guaranteed capacity. Preserve portability so providers can be replaced.

## 8. First milestone acceptance criteria

- Clean setup reproducible from documentation.
- Unit and integration tests run in CI and pass.
- At least one local or mock model adapter works through the same interface.
- Every tool has a permission declaration and denied-action tests.
- An experiment can be repeated with recorded configuration and comparable metrics.
- Dataset and model licences are recorded.
- A backup can be restored.
- No secrets are present in the repository.
- Demo and technical report explain what works and what does not.

## 9. Funding readiness

Maintain:
- Problem statement and research thesis.
- Architecture and milestone roadmap.
- Working demo and reproducible evaluation report.
- Repository history, test/CI evidence and software bill of materials.
- Dataset/model provenance and licence register.
- Hardware benchmarks and capacity plan.
- Itemised budget with quotes, taxes, power/cooling, maintenance and contingency.
- Risk register, data protection plan, security controls and governance.
- Team capability gaps and hiring plan.
- IP ownership and contributor agreements reviewed by qualified counsel.

Request funding against measurable milestones and a specific budget, not a vague promise to build superintelligence.
