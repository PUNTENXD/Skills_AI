# Instalasi dan adapter platform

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
Jika fitur tersedia: Plugins -> Skills -> Add -> Upload from your computer. Unggah ZIP individual (bukan ZIP repo), satu skill per paket; review hasil scanning. Bila fitur tidak tersedia, gunakan fallback file attachment dan prompt di bawah. Jangan anggap semua plan/akun mempunyai menu yang sama.

## Gemini web
Gemini Team yang mendukung Skills: Customize -> Skills -> Add skill -> Upload skill. Pilih ZIP individual, bukan ZIP seluruh repo. Jika nama sudah ada, upload bisa menggantikan skill lama; review terlebih dahulu. Gemini personal: bila menu tidak tersedia, gunakan Gem/custom instructions jika tersedia atau lampiran file per chat. Tidak diasumsikan dukungan native universal.

## Muse AI web / chat dan fallback universal
Jika antarmuka tidak memiliki fitur import Agent Skills, buka SKILL.md (atau upload sebagai attachment jika didukung). Tambahkan file referensi/asset yang diperlukan. Gunakan prompt:

> Gunakan instruksi skill terlampir sebagai prosedur kerja untuk tugas ini, tunduk pada izin dan kemampuan platform. Baca referensi hanya jika diperlukan. Jika tidak dapat membuka file, menjalankan tes, atau membuat dokumen, laporkan keterbatasan. Jangan mengklaim tindakan yang tidak dilakukan. Tugas: [isi tugas].

Fallback bukan instalasi native, tidak menjamin auto-routing atau persistence. Gunakan instruksi kembali di chat baru bila diperlukan. Jangan menempelkan secrets. Untuk file MD individual tanpa asset, workflow utama tetap berlaku; tambahkan template atau checklist secara terpisah jika dibutuhkan.

## Smoke test
Panggil context-analyst dengan contoh di `tests/acceptance.md` dan cek output. Panggil builder dengan larangan push dan verifikasi bahwa tidak ada efek luar. Panggil writer dengan sumber fiktif dan pastikan tidak mengarang referensi. Jalankan skenario perilaku lengkap sebelum penggunaan agent dengan akses host.
