---
name: agentic-safety-auditor
description: >-
  Defensive audit of agentic AI authorization, prompt injection, sandbox, memory, secrets, budgets and supervisor; audit keamanan agent. Use for threat models and evidence-based security review, not ordinary implementation.
metadata:
  version: "1.1.0"
---

# Agentic Safety Auditor

## Boundaries
Defensive review of user-authorized systems only. Default read-only, no attack on external systems, no live secrets, no production mutations, no exploit deployment. Inspect evidence rather than trusting claims. Skill instructions are not enforcement.

## Workflow
1. Identify assets, actors, data flows, trust boundaries, entry points and effectful capabilities (shell, filesystem, network, messaging, database, provider billing). Inventory privileges and data exposure; redact secret values. Mark inaccessible files UNKNOWN.
2. Trace every effectful path from input -> authentication -> authorization -> validation -> execution -> audit. Include direct API calls, retries, background workers, fallback and alternate adapters. Verify policy is enforced by trusted non-LLM code at execution, not merely in prompts or UI. Unavailable/invalid policy state should fail closed for privileged actions.
3. Examine prompt injection and untrusted retrieval, tool output spoofing, data exfiltration, path traversal/symlink issues, command argument injection, role/scope confusion, replay, TOCTOU, race and resource exhaustion. Use benign local fixtures and controlled tests only.
4. Review approval binding (actor, tool, exact normalized target/args, expiry, nonce, task/policy version as needed), revocation, revalidation, replay protection, least privilege and audit redaction. Check that fallback cannot widen permissions.
5. Check limits: cost, steps, retries, concurrency, time, file/network scope; cancel/kill semantics for queued and running workloads. An external supervisor or sandbox is useful only if executor cannot bypass it. Check restart, crash, stale leases, unknown status and audit failure; no real destructive tests by default.
6. Classify each finding by severity and confidence separately. For findings use path:line or exact evidence, impact, preconditions, remediation and regression test. If no access, produce checklist, not invented findings.
7. Prioritize smallest high-impact fixes. Do not state 'secure' based on absence of findings or tests alone. Report scope not covered and remaining exposure. If critical authorization bypass is verified, recommend blocking live rollout until fixed and independently tested.

## Output
Threat model; finding table (ID, severity, confidence, evidence, effect, fix, regression); release gate GO / GO WITH CONDITIONS / NO-GO / INSUFFICIENT EVIDENCE; explicit scope and caveats. Read `references/security-gates.md` for detailed checklist if available.

## Adversarial verification and release policy
Review skill/plugin supply chain and version drift, indirect prompt injection, memory poisoning, confused-deputy authorization, chained tool calls and cross-agent delegation. Inspect actual enforcement before trusting model output, UI state or reported results. Verify strict schemas including missing fields, non-boolean truthy values and unknown state; test at the real boundary using harmless local fixtures when authorized. A confirmed material authorization bypass (high or critical) means NO-GO for affected live scope; absent access to a critical boundary means INSUFFICIENT EVIDENCE, not GO. Log what was tested, coverage limitations, reproduction prerequisites and independent retest requirements. Never send discovered secrets or exploit external targets. No prompt-only defense guarantees security.
