# Penyutradaraan MV untuk night drive

## Mulai dari musik

Cari satu hubungan yang terlihat antara bunyi dan gambar. Dua pluck pendek dapat menjadi dua pantulan terpisah. Saat vokal berhenti, biarkan objek kecil terus bergerak dalam komposisi yang tenang. Simpan ruang terluas untuk perubahan harmoni paling terbuka. Bawa satu bentuk dari shot terakhir kembali ke pembuka. Cocokkan ulang dengan rekaman aktual saat menyunting.

Untuk setiap take tulis satu kalimat tentang apa yang berubah di layar. Buat siluet yang tetap terbaca saat warna dihilangkan. Pertahankan hitam bertekstur, biru malam dan sorot basah. Tempatkan amber hanya pada aksen yang disengaja. Sumber cahaya harus dapat dijelaskan oleh lokasi. Hindari kilat, penanda merek dan pencahayaan yang berkedip acak.

## Pilih alat berdasarkan efek

| Kebutuhan | Arahan kamera | Hal yang diperiksa |
|---|---|---|
| Percepatan | Tracking sejajar roda pada tinggi poros, 50 mm | Air terlempar ke belakang, latar dekat melintas cepat |
| Tegangan | 18 mm mendongak dari kaki struktur, dolly lateral | Diagonal bergerak, sambungan baja tetap utuh |
| Jeda intim | Makro 100 mm pada objek kecil, kamera diam | Satu bidang tajam, cahaya samping menampakkan tekstur |
| Orientasi | Drone nadir 24 mm, seluruh bentuk jalan terlihat | Mobil kecil bergerak sepanjang lintasan, kamera tidak mengejar |
| Pelepasan | Zoom optik keluar 70 ke 40 mm dari tripod | Sudut pandang melebar dari posisi tetap, tanpa paralaks kamera |
| Kesepian | Dolly mundur 35 mm dari benda dekat jendela | Objek dekat mengecil lebih cepat dari latar |

Angka lensa menyampaikan maksud visual setara full-frame. Hasil generator harus dinilai dari perspektif aktual. Nyatakan arah gerakan terhadap layar. Gunakan satu perubahan dominan per take. Bila subjek bergerak kompleks, pertimbangkan kamera diam.

## Sambungan

- Siklus mekanis membutuhkan fase, arah dan laju yang sama. Cari frame terdekat dalam penyuntingan.
- Untuk lintasan satu arah, lewatkan objek gelap yang menutupi lensa sepenuhnya pada kedua ujung. Samakan arah tepi, tekstur dan luminans. Sembunyikan reset hanya selama lensa tertutup.
- Untuk air, beri waktu riak mereda. Untuk zoom, tutup pandangan sebelum perubahan ukuran diulang.
- Loop satu klip berbeda dengan sambungan dua shot. Antarsudut boleh memakai cut musikal atau match cut bentuk. Pada akhir rangkaian periksa juga sambungan terakhir ke pertama. Jangan membalik laju atau menduplikasi frame awal di akhir.
- Sepuluh take memberi 100 detik. Untuk mix panjang, petakan variasi ke frasa dan catat pemakaian ulang. Hindari menyalin keseluruhan blok berulang kali.

## Uji keterbacaan dan mutu

Bandingkan sampel 0, 3, 7 dan menjelang 10 detik dari tiap klip pada 320 × 180. Tutup label adegan. Jika dua gambar hanya dapat dibedakan dari wiper, rambu atau warna, ubah desainnya. Periksa geometri, refleksi, ban, jari, kedipan, arah, kecepatan dan titik potong di ukuran penuh. Putar tiga kali normal dan lambat. Catat gagal, perlu edit atau lolos untuk setiap pasangan. Pemeriksaan teks tidak menilai hasil render.

Simpan sumber asli. Periksa ukuran, fps dan jumlah frame. Skrip check.py menguji master 1920 × 1080, 24 fps konstan, 240 frame per klip. Buat salinan sesuai target sebelum menjalankan seam.py dan periksa judder jika fps sumber berbeda. Jangan menyebut hasil upscale sebagai native 1080p.

## Bacaan

- [Creative Director untuk storyboard musik](https://www.skills.sh/mmcmedia/openclaw-agents/creative-director)
- [Cinematic Direction](https://www.skills.sh/samuraigpt/open-ai-video-agent/cinematic-direction)
- [Cinematography for AI](https://www.skills.sh/ameerbashak/claude-skills/cinematography-for-ai)
- [Google Vids](https://support.google.com/docs/answer/16143507) dan [praktik prompt Veo](https://docs.cloud.google.com/gemini/platform/models/video/best-practice)

Paket ini mandiri. Referensi di atas tidak dipasang sebagai dependensi.
