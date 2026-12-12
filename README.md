# Skills AI — v1.1.0

Kumpulan **6 Agent Skills modular** untuk Muse AI / Muse Code, ChatGPT / Codex dan Gemini. Fokus: pengembangan agentic AI, context engineering, serta penulisan makalah, artikel jurnal, dan laporan dengan sitasi Harvard author-date.

## Daftar skill

| Skill | Kapan digunakan | Hasil |
|---|---|---|
| [agentic-architect](skills/agentic-architect/SKILL.md) | Merancang agent, RAG, memory, model routing dan roadmap | Arsitektur, ADR, acceptance criteria |
| [agentic-builder](skills/agentic-builder/SKILL.md) | Implementasi, debugging, refactor, testing | Patch, hasil test, checkpoint |
| [agentic-safety-auditor](skills/agentic-safety-auditor/SKILL.md) | Audit izin, sandbox, supervisor, prompt injection | Temuan, bukti, release gate |
| [context-analyst](skills/context-analyst/SKILL.md) | Menganalisis chat panjang, repo, konflik informasi, handoff | Context packet dengan status bukti |
| [harvard-academic-writer](skills/harvard-academic-writer/SKILL.md) | Menyusun makalah, jurnal, laporan | Draft berbasis bukti, DOCX/PDF jika didukung |
| [harvard-citation-auditor](skills/harvard-citation-auditor/SKILL.md) | Memeriksa kutipan, DOI, referensi dan klaim | Evidence ledger dan hasil audit |

## Quick start

```bash
git clone https://github.com/PUNTENXD/Skills_AI.git
cd Skills_AI
python3 tools/validate.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 tools/package.py
```

Gunakan Python 3.9+ (pengujian audit: 3.13.5, bukan seluruh rentang versi). Script paket membangun ZIP individual teks di `dist/` dan manifest SHA-256. Jangan upload arsip lama; validator menolak stale ZIP, pindahkan secara manual. Jalankan hanya pada checkout tepercaya tanpa proses lain yang memodifikasi file saat packaging. Kompresi konsisten pada lingkungan Python/zlib yang sama, bukan jaminan identik lintas semua versi. Untuk instalasi native, unggah satu ZIP per skill, bukan ZIP seluruh repository. Alternatif tanpa Git: **Code → Download ZIP**, ekstrak, lalu jalankan script paket dari folder hasil ekstraksi.

### Muse Code dan Gemini CLI (Linux)

Gunakan direktori bersama `~/.agents/skills/` jika discovery aktif. Perintah ini tidak menimpa skill lama:

```bash
mkdir -p "$HOME/.agents/skills"
for skill in skills/*; do
  [ -f "$skill/SKILL.md" ] || continue
  dest="$HOME/.agents/skills/$(basename "$skill")"
  if [ -e "$dest" ]; then echo "SKIP: $dest"; else cp -R -- "$skill" "$dest"; fi
done
```

Muse Code: `muse skills list`. Gemini CLI: `/skills reload`, lalu `/skills list` dalam sesi. Gunakan perintah instalasi native bila folder bersama tidak terdeteksi.

### ChatGPT dan Gemini Web

- ChatGPT (jika tersedia): Plugins → Skills → Create → Upload from your computer, pilih ZIP individual.
- Gemini Team (jika tersedia): Customize → Skills → Add skill → Upload skill.
- Gemini Apps personal yang memiliki fitur Skills: buka Skills → Create/Upload, pilih ZIP individual atau folder dengan SKILL.md di root. Dokumentasi personal kini mendukung impor skill berbasis teks; ketersediaan akun/perangkat dapat berbeda.
- Muse AI Web atau akun ChatGPT/Gemini tanpa menu Skills: lampirkan `SKILL.md` beserta referensi/asset yang diperlukan, lalu minta AI mengikuti prosedurnya. Ini fallback per chat, bukan instalasi native.

Lihat [panduan lengkap platform](platforms/INSTALL.md). Dukungan bergantung versi, akun dan workspace.

## Contoh prompt

| Skill | Prompt |
|---|---|
| Architect | Gunakan agentic-architect. Rancang agent lokal mock-first dengan memory, model routing, budget dan safe mode. Jangan implementasi sebelum review. |
| Builder | Gunakan agentic-builder. Lanjutkan fase yang disetujui, jalankan regression test lokal, laporkan diff dan checkpoint. Jangan push. |
| Safety | Gunakan agentic-safety-auditor. Audit otorisasi executor dan supervisor, sertakan file:line serta negative test yang tersedia. |
| Context | Gunakan context-analyst. Ringkas checkpoint terakhir menjadi context packet; bedakan VERIFIED, REPORTED, INFERRED, UNKNOWN, CONFLICT. |
| Writer | Gunakan harvard-academic-writer. Buat makalah tentang [topik], bahasa Indonesia, sumber terverifikasi, output DOCX/PDF jika didukung. |
| Citation | Gunakan harvard-citation-auditor. Audit semua DOI, sitasi, referensi dan dukungan klaim. Jangan mengarang data. |

### Workflow kombinasi

- Project: Context Analyst → Architect → Builder → Safety Auditor → checkpoint/handoff. Jangan mengubah persetujuan atau scope secara diam-diam.
- Dokumen: Context Analyst (opsional) → Academic Writer → Citation Auditor → final review.
- Gunakan hanya skill yang relevan; jangan memuat seluruh skill dalam satu prompt. Bila tools tidak tersedia, AI harus melaporkan batasannya.

## Template akademik

Folder [assets akademik](skills/harvard-academic-writer/assets/) berisi template Markdown. Template Word terpisah: [makalah](templates/makalah.docx), [jurnal](templates/journal.docx), [laporan](templates/report.docx). Keduanya menyediakan struktur makalah (BAB I–III), jurnal (IMRaD), serta laporan teknis/akademik. [Panduan Harvard](skills/harvard-academic-writer/references/harvard-guide.md) memakai default terinspirasi Cite Them Right Harvard.

Layout default: A4, Times New Roman 12 pt, spasi 1,5, margin 2,54 cm. Harvard mengatur sitasi, bukan layout universal. Pedoman kampus/penerbit lebih diutamakan. Hapus placeholder dan header DRAFT sebelum submit. Jangan membuat hasil riset atau referensi palsu.

## Pengembangan dan pengujian

Struktur setiap skill: `skills/<nama>/SKILL.md`, opsional `references/` dan `assets/`. Tambahkan frontmatter sesuai profil YAML yang dipakai di repo (nama folder, description folded block, metadata version tiga angka), instruksi singkat, workflow, batasan, output dan acceptance criteria. Profil lokal lebih ketat daripada spesifikasi umum: assets/references teks UTF-8 saja, tanpa script otomatis atau symlink. Enam skill inti wajib, tambahan skill baru didukung. Jalankan validator serta buat ulang ZIP setelah perubahan.

- [Acceptance tests](tests/acceptance.md): skenario perilaku lintas platform.
- [Validation notes](tests/validation-result.md): bukti pengujian offline.
- [Audit v1.1.0](docs/AUDIT-2026-12-12.md): temuan, mitigasi, hasil dan batasan.
- [Contoh output & self-review](tests/self-review.md): 21 walkthrough termasuk fixture yang dieksekusi.
- [Protokol eval dan pemeliharaan](docs/MAINTENANCE.md): pengujian lintas model, release gate dan rollback.
- [Eval cases JSON](tests/evals.json): prompt serta acceptance criteria untuk sesi independen.
- [Changelog](CHANGELOG.md): riwayat perubahan.

**Keamanan:** skill adalah instruksi, bukan sandbox atau sistem enforcement. Tidak ada push, deployment, akses kredensial atau aktivasi provider live otomatis. Otorisasi tetap diperlukan. Status: OFFLINE VERIFIED / NATIVE EVAL PENDING. 27 unit test offline lulus; 21 walkthrough bukan 21 eksekusi model independen. Pengujian perilaku native pada akun target belum dijalankan. Jangan gunakan skill sebagai satu-satunya kontrol untuk executor live.

## Referensi

- [Agent Skills specification](https://agentskills.io/specification)
- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Muse Code](https://dev.meta.ai/docs/muse-code/extending)
- [Gemini CLI skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)
- [Gemini Apps personal skills](https://support.google.com/gemini/answer/17094296)
- [Agent Skills evaluation](https://agentskills.io/skill-creation/evaluating-skills)
- [Gemini Team skills](https://docs.cloud.google.com/gemini-enterprise/client/team/web/create-skills)
- [Cite Them Right Harvard](https://www.uwe.ac.uk/study/study-support/study-skills/referencing/cite-them-right-harvard)
