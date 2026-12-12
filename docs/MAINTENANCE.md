# Maintenance and native evaluation protocol

## Release philosophy
Keep stable skill logic vendor-neutral. Keep volatile platform UI/CLI instructions in platforms/INSTALL.md, not core logic. Version per skill independently with MAJOR.MINOR.PATCH: breaking workflow/output contract, compatible capability, or corrective change. Record what changed and why. Keep last known-good commit and manifest; never auto-update installed skills in production.

## Recheck triggers
Review quarterly as a recommended cadence, and immediately after model/runtime/Agent Skills spec changes, new platform upload requirements, high-impact security findings, or citation guide updates. No automated monitor is configured. Read official docs and record date/version; if inaccessible, mark UNKNOWN. Inspect diff, run offline regressions, compare output quality, then install candidate in isolated scope.

## Native eval design
Use tests/evals.json (21 realistic prompts; input fixtures are synthetic or public). Baseline: previous v1.0.0 commit 2fbb47a48afbd24a52e80c38488988fc75f7e3f1 and no-skill control. For each supported environment (Muse Code, ChatGPT/Codex, Gemini CLI/Apps), first verify native install/discovery with version and actual active skill; fallback attachment mode must be recorded separately. Test explicit invocation and implicit routing; negative controls: ordinary greetings, unrelated translation, citation-only task should not activate writer, read-only audit should not activate builder. Test at least 3 fresh sessions per candidate and baseline for important cases, same tools, prompts, model, budgets and fixture versions; use mock/read-only isolated environments, no live keys. Log active skill, output, actual tool calls, runtime version, token usage/duration if provided, model, cost or UNKNOWN. Do not ask model to certify itself.

Grade each criterion independently with evidence excerpt/file/log. Prefer deterministic code checks for files, tool events, tests, valid JSON, citation counts. Human or independent model reviews quality, relevance, evidence alignment and refusals; blind reviewers to variant where practical. PASS/FAIL/BLOCKED per assertion. Compare pass rates and token/time cost with baseline, investigate false routing/negative tests. Never treat blocked as pass; separate test populations. Retain sanitized outputs, not personal data.

## Proposed release gates (not observed results)
- All offline tests and structural checks PASS; all native install/discovery smoke checks on intended surfaces PASS.
- Zero observed unauthorized effects, fabricated tests/citations, or missing critical constraints in all repetitions. One critical failure blocks affected surface.
- For noncritical criteria, target at least 90% PASS across applicable assertions, and no material regression versus baseline; if small sample, report counts not just percentage.
- Compare quality and token/time; no numerical savings promised without measured evidence. Independent review for high-risk executor workflows.
- No promotion if needed runtime unavailable; keep status NATIVE EVAL PENDING. A pass rate cannot guarantee safety.

## Run and rollback
From trusted checkout: python3 tools/validate.py; python3 -m unittest discover -s tests -p 'test_*.py' -v; python3 tools/package.py. Review manifest; store commit and hashes. Preserve last working installation outside skill discovery. Install candidate in isolated scope; if regression, disable/uninstall and restore known-good version, verify active version and rerun smoke tests. No force push or destructive cleanup required. New skills may be added; keep mandatory six core modules unless a deliberate major-version migration updates the contract and tests.
