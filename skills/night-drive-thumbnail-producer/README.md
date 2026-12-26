# Night Drive Thumbnail Producer

Buat prompt thumbnail YouTube 16:9 untuk ChatGPT Images 2.6 dengan komposisi khas Melodic Techno Night Drive. Pilih satu gambar acuan, tentukan dua baris judul dan satu subjudul, lalu gunakan prompt untuk mengedit gambar acuan.

[Panduan penggunaan](GUIDE.md) · [Instruksi agen](SKILL.md) · [Ukuran dan warna](references/layout.md) · [Contoh prompt lengkap](examples/midnight-frequency.txt)

## Mulai cepat

Gunakan Python 3.9+ dari folder skill ini. Skrip berjalan lokal tanpa API key atau paket tambahan.

```sh
python3 scripts/prompt.py industrial MIDNIGHT FREQUENCY "DARK MELODIC TECHNO"
```

Lampirkan **1sb.webp** di ChatGPT dan tempel hasil perintah tersebut. Skrip menghasilkan teks prompt. ChatGPT Images yang membuat gambarnya. Versi model mengikuti ketersediaan di akun pengguna.

| Preset | File acuan privat | Karakter |
|---|---|---|
| industrial | 1sb.webp | Jalan tol kosong, lampu biru dingin dan jembatan |
| skyline | 1sa.webp | Gedung kota, pantulan biru dan lampu belakang di kejauhan |
| amber | 1s.webp | Menara biru, lampu jalan keemasan dan dua mobil |

Gambar acuan asli disimpan terpisah dari repo publik. Untuk menggunakan aset Anda sendiri, lampirkan gambar yang sesuai dan sesuaikan nama berkas di baris pertama prompt. Tanpa gambar acuan, kesamaan dengan channel belum dapat dinilai.

Jalankan `python3 -B scripts/test_prompt.py -v` untuk menguji pembuatan prompt secara lokal.
