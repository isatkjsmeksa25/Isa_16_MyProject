# AI_LOG — Catatan Penggunaan AI

**Proyek:** MenuKu — aplikasi rekomendasi resep berdasarkan bahan yang tersedia  
**Nama:** 16 Isa Fadhil Lufthansa Zhuliand  
**Kelas:** XI TKJ 1

## 1. Tool AI yang dipakai

| Tool | Dipakai untuk |
|---|---|
| ChatGPT | Mencari ide topik, referensi desain UI/UX, kritik desain, logo flat vector, dan scripting QA/screenshot otomatis. |
| OpenCode AI | Asisten coding: merancang modul, menjelaskan error, membuat test, perbaikan UI, dokumentasi, dan packaging. |
| Gemini | Membuat gambar/logo MenuKu yang dipakai sebagai ikon PWA. |
| YouTube short | Referensi cara membuat README GitHub yang interaktif (bukan AI, tapi inspirasi desain). |

Tautan chat ChatGPT: https://chatgpt.com/share/6b0ea378-869c-83ec-a343-eef0fc0985f3

## 2. Tujuan memakai AI

AI dipakai sebagai tutor dan asisten, bukan pengganti kerja sendiri. Tujuannya:

- membantu mencari ide projek yang belum ada di daftar;
- memberi referensi visual UI/UX sebelum dibuat di Python/Kivy;
- mengkritik desain supaya tidak terlihat terlalu “AI slop”;
- membantu membuat logo dan ikon;
- membantu scripting QA otomatis;
- membantu merancang modul, test, dokumentasi, dan packaging.

## 3. Contoh prompt yang ditulis

### ChatGPT

1. `Silahkan lu cari ide untuk topik projek yang ingin kita kerjakan selain dari daftar tersebut`
2. `Ini gambar referensi keseluruhan desain MenuKu yang bisa lu jadikan acuan saat menyusun UI/UX nanti, bre. Gunakan sebagai referensi visual, bukan sebagai kode aplikasi final.`
3. `hasilnya kayak terlalu boring dan terlalu ai slop gak sih??`
4. `gpt, aku butuh semua ini, aku pengen nyoba pake google stitch, tau kan lu?`
5. `coba jelaskan yang ini, gw kemaren kek tertarik gitu buat mengimplementasikan ke app menuku, gimana? apakah bikin ulang?`
6. `ini gimana cara bikin file G:\My App\MenuKu_QA\capture_screen.py ????`

### OpenCode AI

1. `cara memperbaiki tombol detail masakan`
2. `cara membuat web app dari aplikasi MenuKu menjadi web app`
3. `cara membuat aplikasi terasa lebih responsif`
4. `ganti ikon PWA dengan logo baru`
5. `jelaskan ulang yang ada di projekku`

## 4. Bagian yang dibantu AI

### ChatGPT

- Mencari ide topik projek MenuKu.
- Memberi referensi desain UI/UX dan kritik terhadap tampilan yang terlalu polos.
- Membuat konsep logo flat vector dengan warna olive green dan terracotta.
- Membuat versi ikon tanpa tulisan untuk favicon/Android.
- Membantu Stage A2: mengecek dependensi PyAutoGUI, Pillow, dan Pytest.
- Membantu Stage A3: membuat `capture_screen.py` untuk screenshot otomatis.
- Membantu Stage A4: cara menangkap tampilan aplikasi MenuKu.

### OpenCode AI

- Merancang `ingredients.py`, `food_safety.py`, `recommendation.py`, dan `template_recommendation.py`.
- Membuat unit test dengan `unittest`.
- Membuat versi web/PWA di folder `menuku-web`.
- Membuat README interaktif beserta screenshot.
- Membuat naskah dan catatan presentasi.
- Menjelaskan cara build `.exe` dengan PyInstaller.

### Gemini

- Membuat gambar logo baru yang dipakai sebagai ikon PWA.

## 5. Bagian yang aku kerjakan sendiri

- Menentukan ide akhir aplikasi dan nama MenuKu.
- Menentukan lima resep awal dan kategori `main`, `supporting`, `optional`.
- Memilih aturan: katalog diprioritaskan, template hanya fallback.
- Menguji aplikasi manual di Kivy dan browser.
- Memilih challenge keaslian yang akan dikerjakan di video.
- Memutuskan perubahan desain, misalnya tombol detail tetap di bawah panel.
- Menjalankan sendiri perintah dan memverifikasi hasilnya.

## 6. Hal yang aku ubah atau tolak dari jawaban AI

- AI awalnya memberi popup dengan background gelap. Aku ubah supaya terang dan sesuai warna MenuKu.
- AI awalnya menaruh tombol detail di dalam kartu yang ikut scroll. Aku minta tombol dibuat tetap di bawah panel.
- AI menyarankan banyak perubahan line ending. Aku minta disesuaikan dengan baseline Git agar diff bersih.
- AI kadang mengubah ekspektasi test lama. Aku minta tes regresi lima resep tetap dipertahankan.
- Kritik ChatGPT bahwa desain terlalu boring aku pakai sebagai masukan, bukan langsung dijadikan kode final.
- Referensi UI/UX dari ChatGPT hanya dipakai sebagai acuan visual, bukan sebagai source code aplikasi.
- Aku tidak menyalin semua jawaban AI begitu saja; setiap perubahan aku coba dan aku uji lagi.

## 7. Yang aku pelajari dari AI

- AI bisa membantu berpikir, tetapi keputusan akhir tetap milik aku.
- Referensi desain dari AI harus diuji lagi supaya cocok dengan kenyataan.
- Error tidak boleh ditebak; harus dibaca dan dicari penyebabnya.
- Test yang baik membuktikan perilaku, bukan sekadar membuat kode lolos.
- Dokumentasi yang rapi membuat aplikasi lebih mudah dijelaskan ke orang lain.
- Aku bisa menjelaskan ulang kode dengan bahasaku sendiri daripada menghafal baris per baris.
