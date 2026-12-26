# Pemeriksaan metadata

Semua rentang adalah inklusif. Angka minimum berasal dari preferensi pemilik channel. Untuk judul atau tag yang melebihi batas, tulis ulang frasa utuh. Jangan potong di tengah kata. Gunakan UTF-8, normalisasi NFC, dan baris baru LF. Skrip menghitung titik kode Unicode. Periksa kembali karakter gabungan atau emoji di Studio.

- Hitung panjang deskripsi termasuk baris kosong dan hashtag terakhir. Hindari daftar lagu terselubung atau penanda waktu. Periksa ulang isi secara manual.
- Teks tag memakai koma dan satu spasi. Hitungan platform menjumlahkan panjang masing-masing tag bersih, satu pemisah per pasangan berurutan dan dua karakter tambahan untuk setiap tag yang mengandung spasi. Jika mengirim lewat API, pecah menjadi array string bersih. Jangan kirim seluruh baris sebagai satu tag.
- PASS berarti kedua hitungan tag masuk 400–450. WARN berarti masih memenuhi batas wajib tetapi salah satunya di atas 450. FAIL perlu revisi. Status hanya menilai format.
- Jalankan python3 scripts/validate.py references/example.json dan python3 -B scripts/test_validate.py. Contoh Midnight Frequency berbasis konsep dan visual Cold Start. Tinjau kesesuaian dengan audio dan video akhir sebelum terbit.

## Sumber

[YouTube Data API](https://developers.google.com/youtube/data/reference/rest/v3/videos#snippet.tags) · [Tags](https://support.google.com/youtube/answer/146402) · [Hashtags](https://support.google.com/youtube/answer/6390658)

Referensi editorial untuk perbandingan pendekatan adalah [youtube-metadata](https://github.com/eliftforlife/claude-video-editing-skills/tree/main/youtube-metadata), [yt-seo](https://www.skills.sh/uplika/uplika-plugin/yt-seo) dan [Humanizer](https://github.com/blader/humanizer). Paket ini mandiri.
