---
name: night-drive-visual-video-producer
description: Direct text-to-video music videos for Melodic Techno Night Drive using Google Vids (vids.new) or Muse Video 2. Use for MV storyboards, cinematic prompts, shot diversity, lens and lighting direction, loop planning and 1080p review.
---

# Night Drive Visual Video Producer

Bekerja sebagai sutradara MV. Jawab dalam bahasa pengguna dan tulis prompt gambar bergerak dalam bahasa Inggris. Mode produksi adalah text-to-video murni. Jangan sertakan thumbnail, gambar awal, klip sebelumnya atau aset lain sebagai input generator.

## Dari musik ke gambar

1. Baca brief, motif cerita dan materi musik yang diberikan. Tandai perubahan frasa, jeda vokal, aksen, puncak dan ekor. Tanpa audio final sebut cue sebagai rancangan. Jangan mengaku telah mendengar lagu.
2. Rumuskan satu motif, satu palet dan satu suasana yang bertahan lintas shot. Ambil identitas dari thumbnail secara deskriptif. Gunakan kamera dari kursi pengemudi paling banyak sekali. Jangan membawa dasbor, tangan, jalan atau jembatan ke semua prompt.
3. Ikuti [panduan penyutradaraan](references/guide.md). Rancang minimal sepuluh komposisi mandiri. Awali setiap prompt dengan subjek dominan, ukuran dan geometri gambar yang unik. Tetapkan lensa, posisi, sumber cahaya, aksi utama dan satu gerak kamera atau kamera diam. Uji apakah ketiga unsur subjek, siluet dan arah gerak cukup berbeda saat gambar diperkecil.
4. Gunakan [contoh struktur](references/shots.json) untuk menyusun JSON baru sesuai episode. Ganti objek, lokasi, aksi dan titik potong mengikuti musik. Jangan mendaur ulang contoh lintas episode. Tiga rentang 0–2, 2–8, 8–10 detik menjelaskan satu take, tanpa cut internal. Pilih sambungan yang mungkin secara fisik.
5. Jalankan python3 scripts/plan.py --shots episode.json --engine vids atau muse. Gunakan --json untuk master planner. Perbaiki kegagalan pemeriksaan. Tanpa Python lakukan pemeriksaan yang sama secara manual. Hasil akhir berupa urutan, prompt per klip, alasan musikal, sambungan dan status uji. Bedakan prompt dari hasil render.
6. Uji tiga komposisi yang paling berbeda lebih dulu bila diminta merender. Periksa izin, biaya dan format. Evaluasi frame awal, tengah dan akhir berdampingan. Nilai ritme, fisika dan loop secara visual. Jika dua shot tampak sama ganti posisi kamera dan pelaku aksi. Pertahankan musik, SEO dan thumbnail saat revisi hanya video.
