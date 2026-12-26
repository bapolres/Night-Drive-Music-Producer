# Panduan penggunaan YouTube SEO & Metadata

## 1. Pasang atau buka paket

Salin seluruh folder `night-drive-youtube-seo` ke direktori skill agen jika host mendukung SKILL.md. Pertahankan folder agents, references, assets dan scripts. Untuk sesi berbasis chat tanpa pemuat skill, lampirkan [instruksi](SKILL.md), [aturan](references/rules.md) dan [contoh JSON](references/example.json).

## 2. Beri agen bahan yang terverifikasi

- Ambil tema dan genre dari [brief musik](../../templates/brief.json). Catat elemen musik yang benar-benar terdengar pada mix akhir.
- Sertakan teks [thumbnail](../night-drive-thumbnail-producer/README.md) dan detail yang terlihat di [video](../night-drive-visual-video-producer/README.md). Bedakan hasil render dari rencana adegan.
- Pilih satu kebutuhan pendengar, misalnya perjalanan malam. Bila tersedia, lampirkan dua deskripsi terakhir agar agen dapat menghindari pembukaan berulang.

Contoh instruksi untuk Dot, Muse atau Antigravity sesuai kemampuan host masing-masing.

> Gunakan night-drive-youtube-seo untuk Midnight Frequency. Thumbnail bertuliskan MIDNIGHT FREQUENCY dan DARK MELODIC TECHNO. Video uji memperlihatkan jalan basah, lampu biru dan jembatan dari kursi pengemudi. Audio final belum ditinjau. Tulis draf bahasa Inggris tanpa mengarang instrumen, durasi atau lokasi. Pilih satu judul 80–95 karakter. Susun deskripsi 1.500–2.000 karakter tanpa tracklist atau timestamp, lalu tutup dengan lima hashtag unik. Buat tag satu baris dengan koma dan spasi. Targetkan 400–450 karakter pada kedua hitungan. Simpan tiga kolom di draft.json, jalankan validasi bila tersedia dan tampilkan tiga blok siap salin. Pisahkan catatan pemeriksaan dari teks publik.

## 3. Periksa draf

Jalankan dari folder skill. Untuk mencoba sendiri, salin references/example.json menjadi draft.json. Ganti isi ketiga kolom, pertahankan tanda kutip JSON dan gunakan UTF-8.

| Kolom | Isi |
|---|---|
| `title` | Satu string tanpa baris baru |
| `description` | Satu string, gunakan `\n\n` untuk jeda paragraf dan sebelum baris hashtag terakhir |
| `tags` | Satu string seperti `melodic techno, night drive music, dark techno mix`. Contoh singkat ini hanya menunjukkan format |

```sh
python3 scripts/validate.py draft.json
```

| Status | Tindakan |
|---|---|
| PASS | Periksa kebenaran dan gaya bahasa sebelum menyalin |
| WARN | Salah satu hitungan tag di atas 450 tetapi masih dalam batas. Pangkas frasa yang paling lemah dan hitung ulang |
| FAIL | Baca daftar errors, perbaiki kolom terkait lalu jalankan ulang |

Untuk otomatisasi, baca nilai `status` dalam JSON. PASS dan WARN sama-sama mengembalikan kode keluar 0. FAIL mengembalikan 1. JSON yang rusak atau berkas yang tidak ditemukan menghasilkan pesan kesalahan dan kode keluar bukan nol.

Jika `tags` lebih pendek dari `youtube_tags`, lihat [rumus penghitungan](references/rules.md). Untuk mengurangi panjang, hapus varian frasa yang artinya sama. Bila terlalu pendek, tambahkan istilah terkait isi mix yang sudah dikonfirmasi. Jangan memakai genre atau nama artis yang tidak terkait.

## 4. Sunting dan salin

Baca pembukaan tanpa melihat judul. Jika paragrafnya bisa dipakai untuk hampir semua mix, ganti dengan satu detail yang khas. Misalnya, ganti “Immerse yourself in the ultimate music experience” dengan “Blue light runs across the wet road as the bridge comes into view” bila detail itu terlihat. Pastikan tidak ada daftar lagu terselubung. Validator mendeteksi sejumlah pola umum dan tidak dapat menilai seluruh isi atau memastikan akurasi.

Setelah revisi, validasi lagi. Salin judul, deskripsi beserta hashtag, dan tag ke kolom masing-masing di YouTube Studio. Jangan ikut menyalin label, angka validasi atau tanda pagar Markdown. Periksa penghitung Studio sebelum menerbitkan. Simpan draf privat di luar repo publik.
