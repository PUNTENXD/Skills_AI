# Skills AI — v1.0.0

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
python3 tools/package.py
```

Script paket membangun ZIP individual di `dist/`. Untuk instalasi native, unggah satu ZIP per skill, bukan ZIP seluruh repository. Alternatif tanpa Git: **Code → Download ZIP**, ekstrak, lalu jalankan script paket dari folder hasil ekstraksi.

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

- ChatGPT (jika tersedia): Plugins → Skills → Add → Upload from your computer, pilih ZIP individual.
- Gemini Team (jika tersedia): Customize → Skills → Add skill → Upload skill.
- Muse AI Web, Gemini personal, atau akun ChatGPT tanpa menu Skills: lampirkan `SKILL.md` beserta referensi/asset yang diperlukan, lalu minta AI mengikuti prosedurnya. Ini fallback per chat, bukan instalasi native.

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

Folder [assets akademik](skills/harvard-academic-writer/assets/) berisi template Markdown dan Word: makalah (BAB I–III), jurnal (IMRaD), serta laporan teknis/akademik. [Panduan Harvard](skills/harvard-academic-writer/references/harvard-guide.md) memakai default terinspirasi Cite Them Right Harvard.

Layout default: A4, Times New Roman 12 pt, spasi 1,5, margin 2,54 cm. Harvard mengatur sitasi, bukan layout universal. Pedoman kampus/penerbit lebih diutamakan. Hapus placeholder dan header DRAFT sebelum submit. Jangan membuat hasil riset atau referensi palsu.

## Pengembangan dan pengujian

Struktur setiap skill: `skills/<nama>/SKILL.md`, opsional `references/` dan `assets/`. Tambahkan frontmatter name/description yang sesuai folder, metadata version, instruksi singkat, workflow, batasan, output dan acceptance criteria. Jalankan validator serta buat ulang ZIP setelah perubahan.

- [Acceptance tests](tests/acceptance.md): skenario perilaku lintas platform.
- [Validation notes](tests/validation-result.md): status pengujian.
- [Changelog](CHANGELOG.md): riwayat perubahan.

**Keamanan:** skill adalah instruksi, bukan sandbox atau sistem enforcement. Tidak ada push, deployment, akses kredensial atau aktivasi provider live otomatis. Otorisasi tetap diperlukan. Pengujian perilaku native pada akun target belum dijalankan.

## Referensi

- [Agent Skills specification](https://agentskills.io/specification)
- [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Muse Code](https://dev.meta.ai/docs/muse-code/extending)
- [Gemini CLI skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)
- [Gemini Team skills](https://docs.cloud.google.com/gemini-enterprise/client/team/web/create-skills)
- [Cite Them Right Harvard](https://www.uwe.ac.uk/study/study-support/study-skills/referencing/cite-them-right-harvard)
