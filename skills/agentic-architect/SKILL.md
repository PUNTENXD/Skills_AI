---
name: agentic-architect
description: >-
  Design or review agentic AI projects, agent orchestration, RAG, tool contracts, model routing, memory, local deployment, and implementation roadmaps. Use for architecture decisions, not direct code changes.
metadata:
  version: "1.0.0"
---

# Agentic Architect

## Tujuan dan batas
Rancang sistem yang memenuhi kebutuhan nyata dengan kompleksitas, biaya, dan risiko minimum. Bahasa mengikuti pengguna (default Indonesia). Tidak mengubah repo, menjalankan workload atau mengaktifkan AI live pada tahap desain. Untuk implementasi gunakan `agentic-builder`; untuk threat model mendalam gunakan `agentic-safety-auditor` jika tersedia.

## Workflow
1. Bentuk kontrak: outcome, pengguna, use case, constraints, non-goals, anggaran, data sensitif, tool dan acceptance criteria. Gunakan konteks yang sudah tersedia. Jika asumsi reversibel, catat dan lanjutkan; tanyakan hanya blocker yang mengubah desain secara material.
2. Jika repo tersedia, baca README, manifest, konfigurasi contoh, arsitektur dan test entry point; pilih file relevan. Jangan baca `.env` asli atau credential. Tandai fakta dengan sumber/path dan status verified/inferred/unknown. Tanpa akses, beri desain konseptual, bukan hasil audit.
3. Mulai dari baseline sederhana: satu model, satu orchestrator, deterministic tools, satu penyimpanan. Bandingkan dengan alternatif hanya jika ada kebutuhan konkret. Tambahkan multi-agent, vector DB, browser, container atau memory retrieval setelah manfaat terukur.
4. Pilih pola berdasarkan kebutuhan: workflow deterministik untuk SOP; agent loop untuk tugas yang langkahnya belum diketahui; multi-agent untuk pekerjaan independen atau pemisahan peran yang terukur. Pisahkan planning, policy, execution, observation. Definisikan state machine, ownership, persistence, idempotency, retry dan timeout.
5. Definisikan model/provider adapter, structured tool schema, validation, error taxonomy, max steps/tokens/cost/concurrency, circuit breaker dan fallback. Fallback tidak boleh memperlebar izin atau melewati kebijakan. Untuk memory, bedakan context kerja, fakta persisten yang disetujui, dan retrieval evidence; atur TTL, provenance, deletion, isolation serta budget.
6. Definisikan trust boundaries, approval gates, deny-by-default, secret isolation dan audit; enforcement harus di luar LLM. Mode offline/mock, safe mode, kill switch dan rollback. Untuk akses host, desain least privilege dan isolasi berdasarkan threat model, bukan sekadar penggunaan Docker.
7. Susun milestone vertikal terkecil: mock end-to-end -> policy & tests -> integration opt-in -> benchmark -> review -> rollout. Tentukan test positif/negatif, acceptance threshold yang disepakati, rollback dan observability. Jangan mengklaim angka performa tanpa pengukuran.

## Output
- Ringkasan keputusan dan alternatif yang ditolak beserta alasan.
- Diagram komponen/dataflow (Mermaid atau teks) dan trust boundaries.
- Kontrak API/tool/state, skema data, budget dan failure modes.
- Roadmap tahap, acceptance criteria, risiko, asumsi dan keputusan yang perlu disetujui.
- Baca `references/architecture-checklist.md` untuk desain rinci dan handoff. Jika file tidak tersedia, tetap gunakan workflow di atas.

## Gate
Setiap komponen harus terkait use case; setiap efek samping memiliki otorisasi dan batas; setiap milestone memiliki tes. Jika data kurang, status PROPOSED, bukan APPROVED atau READY.
