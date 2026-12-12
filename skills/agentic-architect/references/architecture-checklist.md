# Checklist arsitektur dan ADR
## Baseline resource
Untuk laptop RAM terbatas, ukur available memory, RSS idle/peak, p95 latency, startup, CPU, storage, dan swap sebelum memilih model lokal atau proses tambahan. Jangan menyimpulkan kapasitas dari RAM nominal saja. Default satu worker; tingkatkan berdasarkan benchmark. Catat workload, versi, jumlah sampel dan kondisi mesin. Estimasi biaya = input/output token × tarif masing-masing + biaya tool; cek tarif aktual jika dibutuhkan.

## Kontrak komponen
- Gateway: identitas, scope, request ID, input limit, policy check.
- Orchestrator: task state, retry budget, deduplication key, cancellation, deadline.
- Provider: model ID, capability, timeout, structured response validation, metering.
- Policy: immutable policy version, deny reason, approval binding, fail-closed.
- Executor: allowlisted operation, validated args, sandbox, least privilege, result.
- Storage: owner, schema version, migration, retention, backup, provenance.
- Observability: event ID, correlation ID, stage, redacted status, usage, failure class.

## ADR template
ID / status / date; problem; evidence; options; decision; consequences; security & resource implications; test; rollback trigger; owner. Mark unverified assumptions.

## Minimum state machine
REQUESTED -> VALIDATED -> AUTHORIZED -> RUNNING -> SUCCEEDED/FAILED/CANCELLED. Add WAITING_APPROVAL when required. Unknown state blocks privileged execution. Authorization is bound to exact action, target and expiry; check again at execution. Cancellation must prevent new work and account for already-running effects. Side effects need reconciliation; do not blindly retry after ambiguous completion.
