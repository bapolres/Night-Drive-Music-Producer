# Panduan penggunaan

## 1. Siapkan paket

Jika baru mengunduh repo, buka terminal di direktori utamanya.

```sh
cd skills/night-drive-thumbnail-producer
python3 scripts/prompt.py --help
```

Di Windows, gunakan `py -3` sebagai pengganti `python3` bila perlu. Untuk agen yang membaca SKILL.md, salin seluruh folder night-drive-thumbnail-producer ke direktori skill agen. Pertahankan struktur subfolder. Untuk agen tanpa dukungan instalasi, berikan SKILL.md dan references/layout.md sebagai konteks, lalu lampirkan satu gambar acuan.

Simpan master di perangkat privat. Jika agen membaca berkas lokal, letakkan salinan master di assets/ pada instalasi pribadi. File gambar diabaikan oleh Git dalam paket ini. Jangan paksa unggah gambar privat. Jika memakai ChatGPT di percakapan baru, lampirkan gambar secara langsung.

## 2. Pilih alur kerja

**Dot, Muse, atau Antigravity** dapat menerima instruksi berikut jika host mendukung berkas referensi. Bila akses gambar tidak tersedia, teruskan prompt dan master ke ChatGPT secara manual.

> Gunakan night-drive-thumbnail-producer. Pilih industrial dan acuan 1sb.webp. Baris pertama MIDNIGHT, baris kedua FREQUENCY, subjudul DARK MELODIC TECHNO. Keluarkan prompt lengkap untuk ChatGPT Images dan daftar pemeriksaan visual.

Untuk menggabungkan dengan [Night Drive Music Producer](../../README.md), berikan judul video dan nilai title, theme, preset dari brief musik kepada agen. Skrip CLI menerima argumen teks. Agen memilih judul thumbnail dan preset visual berdasarkan tema keseluruhan mix.

| Preset musik | Pilihan visual awal |
|---|---|
| dark-melodic, hypnotic-underground | industrial |
| rainy-night, cinematic-highway | skyline |
| emotional-progressive | amber |

## 3. Buat prompt

Urutan argumen adalah preset, baris pertama, baris kedua, subjudul. Apit teks beberapa kata dengan tanda kutip. Gunakan huruf kapital. Tambahkan tahun hanya jika sesuai dengan video.

```sh
python3 scripts/prompt.py industrial MIDNIGHT FREQUENCY "DARK MELODIC TECHNO"
python3 scripts/prompt.py skyline "AFTER" "MIDNIGHT" "CINEMATIC MELODIC TECHNO" --scene "Distant riverfront towers in the rain, blue reflections on wet asphalt."
python3 scripts/prompt.py amber "LATE NIGHT" "CRUISE" "MELODIC TECHNO" --background
```

Opsi `--scene` mengganti deskripsi eksterior. Opsi `--background` tetap memerlukan ketiga argumen teks, tetapi menghilangkan instruksi pencetakan judul dari hasil. Gunakan opsi ini jika ingin memasang teks sendiri dengan font asli. Ikuti [ukuran referensi](references/layout.md). Jenis font persisnya belum terverifikasi.

## 4. Render dan periksa

1. Lampirkan master sesuai preset di ChatGPT Images. Salin seluruh prompt dan minta satu gambar 16:9. Gunakan master asli setiap kali membuat episode baru.
2. Periksa ejaan seluruh kata. Pastikan judul putih hangat di atas, cyan di bawah, subjudul putih kecil dan posisi rata kiri. Pada kanvas 1280 × 720, tepi kiri teks sekitar 55 piksel.
3. Periksa dua tangan, setir di tengah bawah, indikator 0 km/h, spion kanan atas, aspal basah dan sudut kanan bawah yang bersih.
4. Periksa keterbacaan saat diperkecil ke 320 × 180. Untuk memperbaiki satu kesalahan, lampirkan kembali master dan hasil terakhir, lalu sebutkan perubahan terbatas. Contoh instruksi berikut mempertahankan komposisi.

> Gunakan gambar pertama sebagai acuan gaya dan edit gambar kedua. Perbaiki hanya baris kedua menjadi FREQUENCY. Pertahankan warna cyan, posisi, tinggi huruf, kabin dan jalan.

Jika tulisan berulang kali meleset, gunakan mode latar tanpa judul dan tambahkan teks melalui templat tetap. Pengujian lokal memeriksa isi prompt. Kualitas render perlu diperiksa secara visual.
