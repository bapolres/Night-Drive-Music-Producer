# Night Drive Visual Video Producer

Susun sepuluh adegan untuk satu putaran 100 detik. Setiap adegan memiliki prompt untuk Google Vids dan Muse Video 2. Semua adegan memakai perspektif pengemudi yang sama. Skrip berjalan lokal dan tidak memakai kuota generator.

[Panduan produksi dan retensi](references/guide.md) · [20 prompt siap salin](examples/midnight-frequency.md) · [Instruksi agen](SKILL.md)

## Mulai cepat

1. Masuk ke folder ini dari root repo dengan `cd skills/night-drive-visual-video-producer`. Gunakan Python 3.9+ dan terminal UTF-8. Di Windows, ganti `python3` dengan `py -3` bila diperlukan.
2. Siapkan satu PNG/JPG landscape tanpa teks dari [thumbnail channel](../night-drive-thumbnail-producer/README.md). Gunakan aset privat Anda sendiri. Jangan masukkan file gambar, lagu atau hasil render privat ke repo publik.
3. Pilih satu perintah berikut. Perintah pertama cocok untuk uji Cold Start 720p. Di PowerShell lama gunakan terminal UTF-8 atau baca hasil langsung tanpa pengalihan ke file.

```sh
python3 -X utf8 scripts/plan.py --engine vids --vids-resolution 720p > preview-vids.md
python3 -X utf8 scripts/plan.py --engine vids > full-hd-vids.md
python3 -X utf8 scripts/plan.py --engine muse > muse.md
```

4. Di [Google Vids](https://vids.new/), lampirkan master sebagai Ingredients, pilih Landscape, satu variasi dan 10 detik. Samakan resolusi di antarmuka dengan prompt. Salin blok adegan 01 saja, lalu pilih Generate dan Insert. Untuk Muse, gunakan blok Muse dengan gambar yang sama. Periksa resolusi unduhan sebelum menyebut hasil sebagai Full HD.
5. Uji sambungan sebelum memakai kuota untuk sembilan adegan berikutnya. Prompt hanya memberikan arahan visual. Periksa gerak pada hasil render yang sesungguhnya.

## Memeriksa sambungan

Pasang FFmpeg dengan libx264 dan ffprobe di PATH. Masukan harus berdurasi 10 detik, 24 fps, 720p atau 1080p. Gunakan nama berkas keluaran baru.

```sh
python3 scripts/seam.py clip01.mp4 -o ulang01.mp4
python3 scripts/seam.py clip10.mp4 clip01.mp4 -o akhir-ke-awal.mp4
python3 -B scripts/test_video.py -v
```

Pratinjau 720p berdurasi enam detik memperlihatkan sambungan pada detik 1, 3 dan 5. Perhatikan jembatan, posisi lampu dan marka jalan. Jika ketiganya meloncat, revisi adegan sebelum menyusun mix. Lihat [panduan](references/guide.md) untuk validasi akhir sepuluh berkas 1080p dengan check.py.

## Penggunaan dengan agen

Arahkan agen ke SKILL.md beserta references dan scripts. Jika agen hanya menerima teks, gunakan contoh prompt siap salin. Sertakan judul, preset dari [brief musik](../../templates/brief.json), dan penanda waktu musik jika ada.

> Buat 10 adegan untuk Midnight Frequency dengan preset industrial. Gunakan Google Vids 720p untuk tes pertama. Pertahankan posisi kabin dan sisakan dua detik untuk kembali ke komposisi pembuka. Tampilkan prompt saja.

Pengujian otomatis memakai klip sintetis. Hasilnya memverifikasi urutan frame pratinjau dan pengaturan teknis. Kelancaran gerakan tetap memerlukan penilaian visual.
