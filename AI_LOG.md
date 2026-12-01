# AI_LOG — Catatan Penggunaan AI

**Proyek:** MenuKu — aplikasi rekomendasi resep berdasarkan bahan yang tersedia  
**Nama:** 16 Isa Fadhil Lufthansa Zhuliand  
**Kelas:** XI TKJ 1

## 1. Tool AI yang dipakai

| Tool | Dipakai untuk |
|---|---|
| OpenCode AI | Asisten coding: merancang modul, menjelaskan error, membuat test, membantu perbaikan UI, dokumentasi, dan packaging. |
| Gemini | Membuat gambar/logo MenuKu yang dipakai sebagai ikon PWA. |
| YouTube short | Referensi cara membuat README GitHub yang interaktif (bukan AI, tapi inspirasi desain). |

## 2. Tujuan memakai AI

AI dipakai sebagai tutor dan asisten, bukan pengganti kerja sendiri. Tujuannya:

- membantu berpikir saat merancang modul;
- menjelaskan konsep Python/Kivy yang belum dipahami;
- mencari penyebab error saat debugging;
- memberi contoh test dan struktur data;
- membantu merapikan dokumentasi.

## 3. Contoh prompt yang ditulis

1. `cara memperbaiki tombol detail masakan`
2. `cara membuat web app dari aplikasi MenuKu menjadi web app`
3. `cara membuat aplikasi terasa lebih responsif`
4. `ganti ikon PWA dengan logo baru`
5. `jelaskan ulang yang ada di projekku`
6. `cara mengganti screenshot README`

## 4. Bagian yang dibantu AI

- Merancang modul `ingredients.py`, `food_safety.py`, `recommendation.py`, dan `template_recommendation.py`.
- Membuat unit test dengan `unittest`.
- Membuat versi web/PWA di folder `menuku-web`.
- Membuat README interaktif beserta screenshot.
- Membuat naskah dan catatan presentasi.
- Menjelaskan cara build `.exe` dengan PyInstaller.

## 5. Bagian yang aku kerjakan sendiri

- Menentukan ide aplikasi dan nama MenuKu.
- Menentukan lima resep awal dan kategori `main`, `supporting`, `optional`.
- Memilih mana yang dipakai: katalog dulu, template hanya fallback.
- Menguji aplikasi secara manual di Kivy dan browser.
- Memilih challenge keaslian yang akan dikerjakan di video.
- Memutuskan perubahan desain yang ingin dipakai, misalnya tombol detail tetap di bawah panel.

## 6. Hal yang aku ubah atau tolak dari jawaban AI

- AI awalnya memberi popup dengan background gelap. Aku ubah supaya terang dan sesuai warna MenuKu.
- AI awalnya menaruh tombol detail di dalam kartu yang ikut scroll. Aku minta tombol dibuat tetap di bawah panel.
- AI menyarankan banyak perubahan line ending. Aku minta disesuaikan dengan baseline Git agar diff bersih.
- AI kadang mengubah ekspektasi test lama. Aku minta tes regresi lima resep tetap dipertahankan.
- Aku tidak menyalin semua saran AI begitu saja; setiap perubahan aku coba dan aku uji lagi.

## 7. Yang aku pelajari dari AI

- AI bisa membantu berpikir, tetapi keputusan akhir tetap milik aku.
- Error tidak boleh langsung ditebak; harus dibaca dan dicari penyebabnya.
- Test yang baik membuktikan perilaku, bukan sekadar membuat kode lolos.
- Dokumentasi yang rapi membuat aplikasi lebih mudah dijelaskan ke orang lain.
- Aku bisa menjelaskan ulang kode dengan bahasaku sendiri daripada menghafal baris per baris.
