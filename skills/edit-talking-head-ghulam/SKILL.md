---
name: edit-talking-head-ghulam
description: Edit video talking head atau podcast menjadi video motion graphic maksimal 60 detik, termasuk mencari poin penting dari video panjang lalu memotongnya. Pakai saat user minta edit talking head, edit podcast, ringkas atau potong video, subtitle animasi, atau motion graphic pada video orang bicara.
---

# Edit Talking Head Ghulam (maksimal 60 detik)

Berkomunikasi dalam Bahasa Indonesia yang sederhana. Hasil akhir: MP4 H.264 + AAC, 30 fps, durasi tidak lebih dari 60 detik.

## 1. Minta bahan (tanya sekali, dalam satu daftar)
Wajib:
- Mode: satu pembicara atau podcast
- Video mentah

Opsional, pakai default jika kosong:
- Video referensi gaya (default: gaya di bagian 4)
- SRT atau transkrip (podcast: berlabel nama pembicara)
- Logo PNG transparan
- Voice over (default: suara asli video)
- Lagu latar dan sound effect (default: tanpa)
- Format (default: 9:16, 1080x1920)
- Warna aksen (default: hijau neon #A6FF1A) dan font
- Teks hook, CTA, nama dan jabatan
- Bahasa subtitle (default: sama dengan video)

Ingatkan bahwa lagu dan logo harus yang boleh digunakan, dan video milik orang lain perlu izin pemiliknya sebelum diunggah ulang.

## 2. Analisis
- Periksa durasi, resolusi, dan audio dengan ffprobe (`scripts/analyze.sh`).
- Jika ada referensi, ambil cuplikan frame dan catat: ritme potongan, gaya subtitle, warna, transisi, sisipan. Tiru gayanya saja, jangan pakai wajah, footage, atau asetnya.
- Transkrip: pakai SRT dari user. Jika tidak ada, coba alat speech-to-text yang tersedia. Jika tidak bisa (misalnya model tidak bisa diunduh), baca subtitle yang menempel di video dari cuplikan frame, dan beri tahu user bahwa transkrip dibaca dari layar. Jangan mengarang isi ucapan.
- Jika video lebih dari 60 detik, jalankan bagian "Cari poin penting dan potong" sebelum menyusun rencana visual.

## Cari poin penting dan potong (video lebih dari 60 detik)
1. Tanya tujuan: edukasi, promosi, atau menarik penonton.
2. Baca seluruh transkrip berwaktu, jangan hanya bagian awal.
3. Tandai kandidat: hook, gagasan utama, angka atau data, contoh menarik, kesimpulan.
4. Tampilkan tabel: waktu mulai dan selesai, isi poin, alasan dipilih, durasi. Total pilihan sekitar 60 detik (biasanya 1 hook, 2-3 poin, 1 penutup).
5. Jika poin penting terlalu banyak, tawarkan 2-3 klip terpisah.
6. Tunggu user menyetujui atau menukar pilihan sebelum memotong.
7. Potong di jeda antarkalimat, bukan di tengah kata. Buang jeda panjang dan pengulangan.
8. Jangan menyambung potongan sampai maksud pembicara berubah. Konteks penting seperti syarat atau pengecualian harus ikut.

## 3. Rencana (tunggu persetujuan sebelum render)
Tampilkan tabel: detik, ucapan, visual, teks, aset. Lalu daftar aset yang masih perlu dikirim. Susunan umum:
- 0-3 detik: hook
- 3-50 detik: isi
- 50-60 detik: kesimpulan dan CTA

## 4. Gaya default
- Subtitle muncul kata per kata, putih, sans-serif. Jika video sudah punya subtitle menempel, pertahankan dan hanya tambah grafis.
- Kata kunci besar, serif miring, warna aksen, bercahaya.
- Angka menghitung naik, hanya angka yang benar-benar diucapkan.
- Bingkai garis dengan titik sudut seperti kotak seleksi desain.
- Gradasi gelap di belakang teks.
- 3-5 sisipan layar penuh (tipografi besar, objek pendukung, latar gelap dengan glow).
- Transisi kilatan cahaya atau blur, secukupnya.
- Visual berganti tiap 1-3 detik, diselingi punch-in.
- Wajah tidak tertutup teks. Teks tetap di area aman platform.
- Sumber 16:9 ke 9:16: crop ke pembicara, jangan memotong subtitle yang sudah menempel. Jika subtitle terpotong, tampilkan shot utuh dengan latar blur.
- Objek 3D atau foto realistis: minta PNG dari user, jika tidak ada pakai bentuk sederhana dan beri tahu.

## 5. Mode podcast (multicam / speaker switching)
- Beberapa kamera: sinkronkan lewat audio, potong ke orang yang sedang bicara.
- Satu kamera lebar: crop ke wajah pembicara (auto reframe). Peringatkan jika resolusi akan pecah.
- Tentukan siapa bicara kapan dari mik terpisah atau transkrip berlabel. Jika tidak ada, minta user memeriksa daftar waktunya.
- Jangan pindah untuk sahutan pendek (iya, hmm). Tahan shot minimal sekitar 2 detik.
- Split screen atas-bawah saat saling menimpali. Sesekali tampilkan reaksi pendengar.
- Tampilkan nama saat tiap orang pertama muncul.

## 6. Render
- Gambar teks dan grafis dengan kode (Python + Pillow), alirkan frame ke ffmpeg. Contoh lengkap: `scripts/render_example.py`.
- Potong audio dengan atrim + fade pendek (0,04 detik) di tiap sambungan, lalu loudnorm.
- Kecilkan musik saat orang bicara. Cegah audio pecah (clipping).
- Render cuplikan beberapa frame dulu untuk memeriksa tata letak.

## 7. Periksa sebelum dikirim
- Durasi file maksimal 60 detik (cek dengan ffprobe).
- Lihat cuplikan frame: ejaan, posisi teks, wajah, subtitle tidak terpotong.
- Subtitle sinkron, kamera sesuai pembicara.
- Sampaikan jujur apa yang tidak bisa dicek (misalnya audio tidak bisa didengar) atau disederhanakan.
