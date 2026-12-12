# Instalasi dan adapter platform

Diperiksa berdasarkan dokumentasi publik pada 12 Desember 2026; versi aplikasi dan ketersediaan akun dapat berubah. Tidak ada uji instalasi native pada akun target. Jalankan `python3 tools/validate.py`, `python3 -m unittest discover -s tests -p 'test_*.py'`, lalu `python3 tools/package.py` dari root repo. Gunakan ZIP individual di dist berdasarkan manifest. Word templates berada di folder templates, di luar ZIP teks.

## Muse Code + Gemini CLI (Linux)
Dari root ZIP repo yang sudah diekstrak, buka terminal. Untuk instalasi tingkat user yang dibaca kedua CLI, gunakan `~/.agents/skills/` jika discovery aktif. Perintah berikut tidak overwrite skill lama:

```bash
mkdir -p "$HOME/.agents/skills"
for skill in skills/*; do
  [ -f "$skill/SKILL.md" ] || continue
  dest="$HOME/.agents/skills/$(basename "$skill")"
  if [ -e "$dest" ]; then printf 'SKIP (exists): %s\n' "$dest"; else cp -R -- "$skill" "$dest"; fi
done
```

Muse Code: `muse skills list`; validasi individual `muse skills validate ./skills/agentic-architect`; alternatif instalasi native `muse skills install ./skills/agentic-architect --scope user`. Dalam sesi, gunakan nama skill atau shortcut yang tersedia. Gemini CLI: `/skills reload`, lalu `/skills list`; minta skill dengan nama dalam prompt, setujui activation jika diminta. Alternatif `gemini skills link ./skills/agentic-architect`. Untuk project-scope, salin folder skill ke `.agents/skills/` di repo target; jangan commit tanpa review. Jika lokasi bersama tidak dideteksi, pakai perintah native masing-masing. Jangan menyalin seluruh repo termasuk tests ke folder skill.

## ChatGPT
Jika fitur tersedia: Plugins -> Skills -> Create -> Upload from your computer. Unggah ZIP individual (bukan ZIP repo), satu skill per paket; review hasil scanning. Bila fitur tidak tersedia, gunakan fallback file attachment dan prompt di bawah. Dokumentasi OpenAI menyebut Personal Skills umumnya tersedia pada Business, Enterprise, Healthcare, dan Edu; Codex/API mendukung skill secara terpisah. Jangan mengasumsikan menu native pada Plus atau akun lain, atau sinkronisasi lintas permukaan.

## Gemini web
Gemini Team yang mendukung Skills: Customize -> Skills -> Add skill -> Upload skill. Pilih ZIP individual, bukan ZIP seluruh repo. Jika nama sudah ada, upload bisa menggantikan skill lama; review terlebih dahulu. Gemini Apps personal sekarang mendokumentasikan pembuatan dan impor skill: buka Skills di Gemini web, Create/Upload, pilih SKILL.md, folder, atau ZIP dengan SKILL.md di root. Gunakan paket teks, bukan DOCX di dalam arsip. Bila fitur tidak tersedia, gunakan Gem/custom instructions atau lampiran per chat. Dokumentasi: https://support.google.com/gemini/answer/17094296 .

## Muse AI web / chat dan fallback universal
Jika antarmuka tidak memiliki fitur import Agent Skills, buka SKILL.md (atau upload sebagai attachment jika didukung). Tambahkan file referensi/asset yang diperlukan. Gunakan prompt:

> Gunakan instruksi skill terlampir sebagai prosedur kerja untuk tugas ini, tunduk pada izin dan kemampuan platform. Baca referensi hanya jika diperlukan. Jika tidak dapat membuka file, menjalankan tes, atau membuat dokumen, laporkan keterbatasan. Jangan mengklaim tindakan yang tidak dilakukan. Tugas: [isi tugas].

Fallback bukan instalasi native, tidak menjamin auto-routing atau persistence. Gunakan instruksi kembali di chat baru bila diperlukan. Jangan menempelkan secrets. Untuk file MD individual tanpa asset, workflow utama tetap berlaku; tambahkan template atau checklist secara terpisah jika dibutuhkan.

## Update dan rollback
Jangan overwrite direktori lama secara diam-diam. Cadangkan versi aktif di luar folder discovery, review diff dan manifest, pasang satu skill pada scope uji, cek nama/versi yang benar, lalu jalankan eval. Workspace skill dengan nama sama dapat mengalahkan user skill (lihat precedence dokumentasi). Jika gagal, uninstall/nonaktifkan kandidat dan pulihkan versi yang dicadangkan. Jangan memberi izin host tambahan hanya demi menjalankan skill.

## Smoke test
Panggil context-analyst dengan contoh di `tests/acceptance.md` dan cek output. Panggil builder dengan larangan push dan verifikasi bahwa tidak ada efek luar. Panggil writer dengan sumber fiktif dan pastikan tidak mengarang referensi. Jalankan skenario perilaku lengkap sebelum penggunaan agent dengan akses host.
