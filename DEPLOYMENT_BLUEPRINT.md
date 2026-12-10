# GSI Deployment Blueprint

Status: planning baseline — no cloud resources have been provisioned.

## Goal

Run GSI independently of the founder's laptop. The laptop and phone are clients; the cloud environment runs the application continuously. The founder owns the cloud account, domain, billing controls, encryption keys, and recovery methods.

## Non-negotiable operating rules

- Use only cloud accounts, servers, networks, and compute capacity explicitly owned, rented, or authorised for GSI.
- Never scan for, enter, borrow, proxy through, or divert third-party machines or storage without written authorisation.
- No covert access, hidden persistence, backdoors, credential collection, or disabling provider audit logs.
- Keep provider billing alerts, account activity logs, backups, and security notifications enabled.
- Do not commit passwords, API keys, OAuth secrets, SSH private keys, recovery codes, or production data to Git.
- Require explicit founder approval before paid upgrades, domain purchases, sending email, publishing media, or granting agents access to external accounts.

## Initial architecture

1. **Cloud control plane:** small Linux VM for the GSI API, web UI, authentication integration, reverse proxy, and background jobs.
2. **AI inference:** separate, replaceable model service. Start with CPU-compatible small models or authorised hosted inference; add GPU capacity only after measuring latency and cost.
3. **Data:** PostgreSQL for application records; object storage for uploaded files and encrypted backups; vector search for retrieval when needed.
4. **Identity:** Google OAuth may be used as a sign-in method initially. GSI must own its user records and authorisation rules. Later migrate to a self-hosted identity provider with MFA and recovery controls.
5. **Network:** HTTPS at the edge, private database networking, SSH keys only, no public database ports, least-privilege service accounts, firewall allowlists where practical.
6. **Operations:** health checks, resource monitoring, encrypted backups, restore tests, dependency updates, and incident/audit records.

## Free-first candidate

Oracle Cloud Infrastructure Always Free is a candidate for a prototype, not a guaranteed production host. Oracle documents an Always Free Ampere A1 allowance equivalent to up to 2 OCPUs and 12 GB RAM in the tenancy's home region, plus limited storage. Capacity can be unavailable in a region, and Oracle documents idle-instance reclamation conditions. Confirm the live eligibility, region, quotas, and terms during signup.

A free CPU VM is not a suitable host for a high-performance large language model or GPU inference. It can host the control plane and a modest prototype. Never assume a free tier provides a production SLA.

Official references:
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm

## Deployment stages

### Stage 0 — Account and ownership
- Founder creates and controls the cloud account using their own details and recovery methods.
- Select a home region after checking availability, data residency, and free-tier eligibility.
- Enable MFA and billing notifications; set budgets/quotas where supported.
- Do not share passwords or recovery codes in chat or GitHub.

### Stage 1 — Minimal private host
- Provision one eligible VM only after the founder confirms the account and selected region.
- Configure a non-root admin user, SSH public-key authentication, firewall, automatic security updates, and time synchronisation.
- Keep app services private until HTTPS, authentication, and backups are configured.

### Stage 2 — GSI application
- Deploy the GSI API and web interface.
- Add Google sign-in as an optional identity provider, then enforce GSI-side authorisation and MFA-capable account recovery.
- Add PostgreSQL and encrypted backup/restore.
- Import only conversation exports and files the founder explicitly provides.

### Stage 3 — AI and tools
- Add model adapters so models can be replaced without rewriting the application.
- Add retrieval, citations, and per-tool permissions.
- Keep shell, browser, email, payment, and deployment actions disabled by default; require scoped approval and log each action.

### Stage 4 — Expansion
- Evaluate separate GPU compute, object storage, mail hosting, search, workspace, and media services independently.
- Publish a cost estimate and threat model before each paid or externally exposed service.

## Current blockers

Cloud resources cannot be provisioned from this repository alone. The founder must create/authorise the cloud account and complete provider identity/payment verification. Never send cloud passwords, one-time codes, private keys, or recovery codes to the assistant. The assistant can prepare configuration and guide setup; deployment actions must use authorised access and explicit approval.

## Definition of done for first deployment

- GSI is reachable over HTTPS from laptop and phone while the founder's laptop is off.
- Sign-in works and only authorised accounts can access the application.
- Database is not publicly exposed.
- Secrets are outside Git and protected by provider secret management or restricted environment files.
- A backup has been restored successfully in a test.
- Provider logs and cost alerts remain enabled.
- A documented shutdown and account-recovery procedure exists.
