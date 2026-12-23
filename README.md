# Edit Talking Head Ghulam

Skill Claude untuk mengedit video **talking head** atau **podcast** menjadi video motion graphic **maksimal 60 detik** (MP4, 30 fps). Bisa juga mencari poin penting dari video panjang (misalnya 8 menit) lalu memotongnya jadi 1 menit.

## Isi
- `skills/edit-talking-head-ghulam/SKILL.md`: instruksi utama skill
- `scripts/analyze.sh`: cek info video, jeda sunyi, dan lembar cuplikan frame
- `scripts/render_example.py`: contoh render (potong, crop 9:16, kata kunci neon, transisi, audio)

## Fitur
- Alur: minta bahan, analisis, rencana (tunggu persetujuan), render, periksa
- Gaya default: subtitle putih, kata kunci serif miring hijau neon, bingkai seleksi, transisi kilat
- Mode satu pembicara dan mode podcast (multicam / speaker switching)
- Cari poin penting, lalu potong sekitar 60 detik

## Cara pasang
1. Salin folder `skills/edit-talking-head-ghulam` ke folder skill Anda (misalnya `~/.claude/skills/` untuk Claude Code), atau zip folder itu dan unggah sebagai skill di pengaturan Claude jika organisasi Anda mengizinkan.
2. Kirim video ke Claude dan tulis: **"Edit talking head ini jadi 60 detik."**

## Kebutuhan skrip
Python 3, `pillow`, `numpy`, dan `ffmpeg`.

## Catatan
- Skill ini berisi panduan kerja. `render_example.py` hanya contoh, bukan alat satu klik.
- Gunakan lagu, logo, dan video yang Anda punya izinnya.

Lisensi: MIT
