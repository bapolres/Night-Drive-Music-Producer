# Midnight Frequency • Panduan produksi

**Target** — 10 klip mandiri × 10 detik, 1920 × 1080, 16:9, 24 fps konstan. Total 100 detik atau 2.400 frame tanpa tumpang tindih. Setiap klip harus bisa diulang sendiri. Uji terpisah untuk putaran penuh dari adegan 10 ke 1.

## Sebelum membuat video

Gunakan thumbnail industrial yang disetujui sebagai acuan. Buat satu gambar bersih PNG atau JPG 16:9. Pakai instruksi berikut di ChatGPT Images dengan thumbnail terlampir.

> Remove all headline and subtitle lettering. Restore the dark sky under it. Keep the exact cockpit, two hands, wet asphalt, blue industrial lighting, vanishing point and upper-right mirror. Dim only the speed digits until unreadable so the car can plausibly travel forward. Keep the rest of the dashboard unchanged. Keep the original overpass ahead at the same distance, with all lamp positions unchanged. No new type or branding. Full frame 16:9.

Gunakan gambar bersih yang sama setiap kali. Hindari angka 0 km/h pada mobil bergerak. Untuk versi diam, pertahankan angka nol, hentikan paralaks jalan dan gunakan ritme cahaya jauh serta air hujan sebagai gerak. Jangan mencampur dua mode dalam satu rangkaian.

## Dua jalur produksi

- **Google Vids** — Buka [vids.new](https://vids.new/) → Create AI videos → Create → Ingredients. Masukkan satu master. Di Omni pilih Landscape, 10 detik, satu variasi dan 1080p bila tersedia. Untuk uji 720p yang disetujui, pilih 720p di antarmuka dan gunakan --vids-resolution 720p saat menyusun prompt. Buat satu klip per prompt lalu pilih Insert agar klip tersimpan di proyek. Jika ingin memulai dari gambar, coba Animate dengan JPG/PNG dan periksa resolusi hasil. Fitur bergantung pada akun. Ingredients adalah acuan visual dan tidak menjamin bingkai pertama persis.
- **Muse Video 2** — Lampirkan master ke Muse sebagai gambar referensi. Minta satu klip 10 detik per prompt. Periksa resolusi unduhan. Spesifikasi Meta mencantumkan 720p. Jika perlu, naikkan resolusi sekali saat ekspor dan tandai sebagai upscale. Jangan sebut hasil tersebut 1080p native.

Untuk sumber Muse 16:9 yang sudah benar durasinya, contoh konversi visual tanpa audio berikut memakai FFmpeg. Periksa gerak bila frame rate sumber berbeda. Konversi tidak memperbaiki sambungan.

```sh
ffmpeg -n -i muse01.mp4 -an -vf "scale=1920:1080:flags=lanczos,setsar=1,fps=24" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart final01.mp4
```

## Retensi dan musik

- **Struktur** — Ikuti satu rute fiktif sepanjang malam. Motif jalan layang menghubungkan lokasi. Pertahankan kabin dan perspektif, variasikan ruang di balik kaca. Jangan buka dengan logo.
- **Pengalaman** — Detik 0–4 memperkenalkan lokasi, 4–8 mengembangkan detail, dan 8–10 mengembalikan komposisi awal. Hindari strobo, teks, wajah baru, pelat terbaca dan kecepatan ekstrem. Pantulan harus bergerak mengikuti sumber cahaya. Jaga sisi kiri tetap gelap seperti thumbnail.
- **Narasi** — Dari rasa sendiri menuju rasa lapang, lalu pulang ke keheningan. Cahaya hangat muncul singkat sebelum puncak kota di adegan 8. Adegan terakhir menyisakan sepasang lampu biru yang membuka putaran berikutnya.
- **Audio** — Pakai master musik pengguna secara utuh di jalur terpisah. Matikan audio generatif. Petunjuk musik di bawah adalah sasaran editorial. Sesuaikan posisi momen di dalam klip dengan rekaman aktual. Pada 124 BPM, 10 detik ≈ 20,67 ketukan sehingga potongan tidak selalu jatuh pada ketukan pertama. Jangan mengubah tempo lagu demi batas klip. Bila diperlukan, tambahkan hanya ambience hujan yang halus, konsisten dan berizin.
- **Mix panjang** — Gunakan 100 detik sebagai unit uji. Untuk 39 menit ada 234 slot 10 detik. Siapkan variasi baru per bagian lagu. Hindari menyalin urutan yang sama 23 kali.

## Pelajaran dari uji Cold Start

Pada uji 720p, kabin stabil tetapi posisi jembatan dan lampu berbeda menjelang akhir. Gambar master memperlihatkan jembatan di depan mobil. Pertahankan jarak itu saat putaran kembali ke awal. Pada kecepatan 72 km/jam, mobil menempuh 200 m dalam 10 detik. Jika jembatan pertama berjarak 40 m, letakkan jembatan kedua 240 m dari posisi awal. Angka ini ilustrasi geometri dan perlu diverifikasi pada hasil. Jangan meminta mobil berhenti atau sudah berada di bawah jembatan ketika klip berakhir.

Buat pratinjau lokal tanpa audio dengan FFmpeg. Satu input menguji pengulangan klip itu sendiri. Dua input menguji perpindahan antarklip. Skrip mengambil 24 frame terakhir dan 24 pertama, lalu memutar sambungan tiga kali. Pada 24 fps, periksa detik 1, 3 dan 5. Batas antarulangan pratinjau di detik 2 dan 4 hanya untuk mengulang pemeriksaan. Gunakan sumber 10 detik 24 fps. Skrip tidak memperbaiki video atau mengirimnya ke layanan lain.

```sh
python3 scripts/seam.py final01.mp4 -o loop01.mp4
python3 scripts/seam.py final10.mp4 final01.mp4 -o sambungan10-01.mp4
```

Jika jembatan atau lampu berpindah secara tiba-tiba, tandai klip untuk revisi. Saat pembuatan ulang diizinkan, kurangi jumlah objek bergerak dan gunakan satu pola lampu berulang. Nilai hasil baru secara terpisah.

## Pemeriksaan sambungan

1. Coba adegan 01 terlebih dahulu. Periksa durasi dan kesinambungan sebelum merender sisanya. Tempel hanya satu blok prompt untuk generator pilihan per klip.
2. Pada 24 fps, cek frame 228–239 lalu 0–11 dari pengulangan dan klip berikutnya. Frame 239 harus bergerak alami ke frame 0. Hindari menyisipkan salinan frame pembuka di akhir.
3. Putar tiga kali pada kecepatan normal dan perlahan. Cocokkan posisi setir, jari, lampu, fase garis jalan, arah refleksi dan kecerahan. Tolak kamera melompat, gerak mundur, jari berubah, jalan meleleh atau satu frame beku.
4. Bila ada loncatan, ulangi klip dengan acuan yang sama dan sederhanakan eksterior. Untuk kesalahan kecil saja, jahit ulang daerah gelap di balik jembatan memakai frame cadangan atau interpolasi lokal. Periksa bayangan ganda. Pertahankan 240 frame per klip. Jangan memakai ping-pong atau memendekkan total lewat crossfade bertumpuk.
5. Jalankan pemeriksaan teknis dengan Python 3.9+ dan ffprobe. Skrip memeriksa frame, laju nominal dan rata-rata, dimensi serta durasi. Pemeriksaan visual tetap diperlukan.

```sh
python3 scripts/check.py final01.mp4 final02.mp4 final03.mp4 final04.mp4 final05.mp4 final06.mp4 final07.mp4 final08.mp4 final09.mp4 final10.mp4
```

## Referensi

[Meta Muse Video 2](https://dev.meta.ai/models/muse-video) · [Google Vids](https://support.google.com/docs/answer/16143507?hl=en) · [Muse Video Prompt Skill](https://github.com/masonmosen/muse-video-prompt-skill) · [Seamless Loop](https://www.skills.sh/vidmoat/skills/seamless-loop)
