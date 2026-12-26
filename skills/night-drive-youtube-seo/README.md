# Night Drive YouTube SEO & Metadata

Skill untuk menulis judul, deskripsi dan tag berbahasa Inggris bagi Melodic Techno Night Drive. Agen menulis dan menyunting draf. Skrip Python memeriksa format secara lokal tanpa API key. Paket ini tidak mengunggah video atau mengubah channel.

[Panduan penggunaan](GUIDE.md) · [Instruksi agen](SKILL.md) · [Contoh Midnight Frequency](references/example.json) · [Aturan hitung](references/rules.md)

## Standar channel

| Bagian | Batas dan format |
|---|---|
| Judul | 80–95 karakter, satu baris |
| Deskripsi | 1.500–2.000 karakter termasuk spasi, baris baru dan hashtag |
| Isi | Tanpa tracklist, bab atau penanda waktu |
| Hashtag | Minimal 5 yang unik dan relevan pada baris terakhir |
| Tag video | 400–500 karakter, target 400–450 untuk kedua cara hitung. Gunakan koma dan satu spasi |

## Uji cepat

Dari direktori utama repo dengan Python 3.9 atau lebih baru, jalankan perintah berikut.

```sh
cd skills/night-drive-youtube-seo
python3 scripts/validate.py references/example.json
python3 -B scripts/test_validate.py -v
```

Di Windows, gunakan `py -3` sebagai pengganti `python3` jika diperlukan.

Contoh Midnight Frequency menghasilkan **PASS** dengan judul 83 karakter, deskripsi 1.620 karakter, 5 hashtag, tag 426 karakter dan estimasi hitungan YouTube 446. Contoh ini draf berdasarkan konsep dan visual. Cocokkan dengan audio dan video final sebelum dipublikasikan.

## Mulai dengan agen

Muat [SKILL.md](SKILL.md) di agen yang mendukung instruksi berkas. Sertakan ringkasan mix, teks thumbnail, dan catatan dari hasil render. Gunakan [contoh instruksi](GUIDE.md#2-beri-agen-bahan-yang-terverifikasi) untuk meminta draf baru. Agen tanpa Python dapat menyiapkan JSON untuk diperiksa terpisah.
