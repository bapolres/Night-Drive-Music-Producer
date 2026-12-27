# Night Drive Music Producer

Skill untuk menyusun musik dan lirik orisinal Melodic Techno Night Drive. Mendukung pratinjau Suno v6.1 secara lokal. Generasi audio memerlukan Kie.ai MCP pada aplikasi agen.

## Mulai

Buka folder skill di agen yang mendukung SKILL.md. Untuk agen berbasis teks, lampirkan SKILL.md beserta referensi, preset dan contoh JSON. Jika agen tidak dapat membaca berkas lain, sertakan isinya dalam konteks. Konfigurasi MCP terpisah untuk setiap host yang membutuhkan akses Kie.ai.

**Contoh instruksi**

> Gunakan night-drive-music-producer untuk membuat satu lagu pembuka tentang tiket feri terakhir. Pilih rainy-night, 122 BPM, vokal alto, lirik Inggris. Buat dua opsi hook, pilih satu dan tampilkan pratinjau lengkap beserta penilaiannya. Jangan kirim ke API.

## Uji lokal

Jalankan dari direktori yang berisi SKILL.md dengan Python 3.9 atau lebih baru, tanpa dependensi eksternal.

```sh
python3 -B scripts/test_producer.py -v
python3 scripts/producer.py templates/brief.json memory/catalog.json
```

Bandingkan hasil dengan templates/preview.json. Untuk produksi, salin templates/brief.json ke folder proyek di luar paket dan ganti isi kreatifnya. Salin memory/catalog.json hanya sekali ke folder proyek. Pakai katalog itu bersama untuk semua lagu. Simpan hasil review dan ID audio secara privat.

## Pembagian kerja opsional

- Dot menyusun konsep dan urutan track.
- Muse menulis lirik dan mengulas dua hook.
- Antigravity memvalidasi JSON dan memeriksa skema MCP.

Setiap agen juga dapat mengikuti alur lengkap secara mandiri. Kompatibilitas host perlu diuji saat pemasangan. Skrip hanya memvalidasi data lokal. Agen yang terhubung ke MCP menangani pengiriman berbayar setelah ada izin.

## Referensi

- [Kie.ai Music API](https://docs.kie.ai/suno-api/generate-music)
- [Kie.ai MCP](https://kie.ai/cli)
- [Channel](https://www.youtube.com/@melodic-techno-night-drive)

## Thumbnail video

Gunakan [Night Drive Thumbnail Producer](skills/night-drive-thumbnail-producer/README.md) untuk membuat prompt thumbnail dari tema mix. [Panduan penggunaan](skills/night-drive-thumbnail-producer/GUIDE.md) mencakup tiga preset, contoh MIDNIGHT FREQUENCY dan pemeriksaan visual.

## Visual video

[Night Drive Visual Video Producer v2](skills/night-drive-visual-video-producer/README.md) menyusun [10 take text-to-video untuk Google Vids dan Muse Video 2](skills/night-drive-visual-video-producer/examples/midnight-frequency.md) dengan sudut kamera berbeda, satu POV pengemudi, cue musik, arahan lensa dan cahaya, serta pemeriksaan variasi dan loop. Setiap prompt berdiri sendiri tanpa gambar awal.

## YouTube SEO & Metadata

[Night Drive YouTube SEO](skills/night-drive-youtube-seo/README.md) membantu agen menyusun judul, deskripsi, hashtag dan tag video. [Panduan penggunaan](skills/night-drive-youtube-seo/GUIDE.md) memuat contoh instruksi, cara menjalankan validator dan cara membaca hasilnya.
