# Night Drive Visual Video Producer · v2

Susun MV dari teks dengan sepuluh sudut berbeda. Satu palet biru dan motif cahaya menjaga identitas kanal. Hanya satu adegan memakai kamera pengemudi. Setiap take berdurasi 10 detik dengan target 16:9 Full HD.

## Cara cepat

1. Buka [contoh Midnight Frequency](examples/midnight-frequency.md). Pilih blok Google Vids atau Muse Video 2 sesuai generator. Untuk agen, buka [SKILL.md](SKILL.md) dan berikan cerita, mood serta cue musik.
2. Di [vids.new](https://vids.new) pilih Generate video atau pilih mode text-to-video di Muse. Mulai generasi baru tanpa media, frame awal, referensi, atau perpanjangan klip. Tempel satu blok teks saja. Atur 10 detik, 16:9, 1080p jika tersedia. Periksa opsi aktual dan kuota. Jika durasi berbeda, sesuaikan pembagian waktu sebelum membuat klip.
3. Bandingkan 01, 03 dan 05 terlebih dahulu. Kemudi, kipas dan bundaran dari atas harus langsung dapat dibedakan. Tinjau hasil sebelum melanjutkan. Bisukan trek generator dan gunakan musik terpisah saat menyunting.
4. Baca [panduan lensa, cahaya dan loop](references/guide.md). Titik sambung adalah target yang memerlukan verifikasi setelah render.

## Episode khusus

Salin [shots.json](references/shots.json) sebagai episode.json. Susun ulang objek dan peristiwa mengikuti musik. Setiap objek berisi name, cue, view, opening, rig, first, action, join dan check. Gunakan view driver hanya untuk POV pengemudi. Tulis panjang fokus dalam mm pada rig. Gunakan bahasa Inggris untuk lima bidang prompt dari opening hingga join.

Jalankan dari folder ini dengan Python 3. Perintah pertama menghasilkan contoh bawaan. Perintah kedua memakai data episode Anda.

~~~bash
python3 scripts/plan.py --engine vids
python3 scripts/plan.py --shots episode.json --engine both --json > prompts.json
python3 scripts/plan.py --engine vids --vids-resolution 720p
python3 -B scripts/test_video.py -v
~~~

Validator menolak kurang dari 10 shot, kurang dari 8 kategori pandang, pengulangan POV pengemudi, instruksi gambar yang dikenali dan sejumlah duplikasi. Ambang Jaccard 0,60 untuk kosakata dua prompt adalah pengingat editorial. Periksa keluaran visual secara terpisah.

## Setelah render

Gunakan FFmpeg dan ffprobe untuk uji media pada salinan master 24 fps yang sudah sesuai durasi. Urutkan nama klip dengan dua digit.

~~~bash
python3 scripts/check.py master/*.mp4
python3 scripts/seam.py master/01.mp4 -o loop01.mp4
python3 scripts/seam.py master/10.mp4 master/01.mp4 -o last-first.mp4
~~~

Skrip menyusun prompt dan membantu pemeriksaan lokal. Tidak ada panggilan generator, pemakaian kredit, penjadwalan atau unggahan otomatis.
