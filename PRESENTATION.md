# Naskah Video Presentasi — MenuKu

**Judul video:** PROJEK PYTHON - 16 Isa Fadhil Lufthansa Zhuliand - XI TKJ 1 - MenuKu  
**Total durasi target:** ±17 menit  
**Repo:** https://github.com/isatkjsmeksa25/Isa_16_MyProject  
**Web:** https://isa-16-my-project.vercel.app  

> Catatan: ini bukan naskah untuk dibaca kaku. Pakai sebagai poin, lalu jelaskan dengan bahasamu sendiri.

---

## Bagian 1 — Pembukaan (±30 detik, wajah tampil)

”Assalamualaikum, saya Isa Fadhil Lufthansa Zhuliand, absen 16, kelas XI TKJ 1. Hari ini saya mempresentasikan projek saya yang berjudul **MenuKu**, aplikasi Python yang membantu pengguna menemukan ide masakan dari bahan yang tersedia di dapur.”

Tampilkan wajah, lalu transisi ke rekam layar.

---

## Bagian 2 — Latar Belakang dan Tujuan (±1 menit)

Jelaskan:

- Masalahnya: sering bingung mau masak apa walaupun bahan di dapur sudah ada.
- Calon pengguna: pelajar, mahasiswa, atau siapa pun yang ingin ide masakan cepat.
- Tujuan: memasukkan bahan -> mendapat rekomendasi resep + bahan yang kurang + langkah memasak.

Fitur utama yang disebutkan:

1. normalisasi dan alias bahan;
2. pemeriksaan bahan berisiko;
3. rekomendasi 25 resep katalog;
4. rekomendasi alternatif dari 9 template;
5. detail resep dan Menu Acak.

---

## Bagian 3 — Proses Pembuatan (±2 menit)

Ceritakan urut:

1. Ide awal: aplikasi rekomendasi resep sederhana.
2. Tahap 1: memisahkan data resep ke `recipe_data.py` dan membuat tes regresi.
3. Tahap 2: menambah normalisasi dan alias di `ingredients.py`.
4. Tahap 3: menambah `food_safety.py` supaya bahan berisiko tidak dipakai.
5. Tahap 4: membuat `recommendation.py` beserta ranking deterministik.
6. Tahap 5: integrasi ke UI Kivy `main.py`.
7. Tahap 6: perbaikan kartu resep dan popup detail.
8. Tahap 7: perluasan katalog jadi 25 resep, template alternatif, dan versi web/PWA.

Jawab juga:

- Paling mudah: normalisasi alias.
- Paling sulit: ranking dan fallback template.
- Kendala terbesar: tombol detail tidak bisa diklik karena tinggi tombol jadi 0.
- Cara mengatasi: dibaca perilaku layout Kivy, lalu tombol diberi tinggi tetap.

Tunjukkan riwayat commit di GitHub sebagai bukti proses.

---

## Bagian 4 — Alur Program (±1,5 menit)

Tampilkan `docs/flowchart.md` atau diagram yang sudah dibuat. Jelaskan:

- mulai dari input bahan;
- normalisasi + alias;
- cek keamanan;
- percabangan `only_risky`;
- rekomendasi katalog;
- jika katalog kosong, masuk ke template alternatif;
- tampilkan hasil;
- Menu Acak mengambil dari hasil yang sama.

Contoh percabangan:

```python
if result.only_risky:
    self.show_message(result.message)
    return
```

Contoh perulangan:

```python
for recommendation in result:
    self.render_recipe(recommendation)
```

Program berakhir setelah hasil ditampilkan atau pesan ditampilkan.

---

## Bagian 5 — Demo Jalannya Program (±2 menit, rekam layar)

Jalankan aplikasi dari `main.py` atau buka web PWA.

### Skenario normal

Input:

```text
nasi, telur, bawang putih
```

Tunjukkan:

- bahan masuk sebagai chip;
- klik Cari Resep;
- rekomendasi muncul berurutan;
- klik Lihat Detail Masakan;
- popup menampilkan bahan dan langkah;
- klik Tutup.

### Skenario salah / khusus

Input:

```text
keong, fugu
```

Tunjukkan:

- peringatan bahan berisiko;
- pesan `ONLY_RISKY_MESSAGE`;
- tidak ada resep yang ditampilkan.

### Skenario alternatif

Input:

```text
brambang, tahu, tempe, kecap
```

Jelaskan bahwa `brambang` berubah jadi `bawang merah`.

### Menu Acak

Klik Menu Acak dengan bahan yang tersedia, lalu tunjukkan hasil acak dari rekomendasi.

---

## Bagian 6 — Penjelasan Source Code (±3 menit, rekam layar)

Buka editor dan zoom sampai tulisan terbaca.

### Potongan 1 — `recommendation.py`

```python
if not matched_main:
    continue
```

Jelaskan: resep hanya masuk kalau minimal satu bahan utama cocok. Kalau diubah menjadi `if not matched_ingredients`, resep yang cuma cocok di bahan pendukung juga ikut masuk, sehingga aturan Stage 4 rusak.

Lalu tunjukkan sort:

```python
recommendations.sort(
    key=lambda item: (
        -len(item.matched_main),
        -len(item.matched_supporting),
        -len(item.matched_ingredients),
        len(item.missing_ingredients),
        -len(item.matched_optional),
        item.recipe["name"],
    )
)
```

Jelaskan prioritasnya sesuai juknis internal kita.

### Potongan 2 — `food_safety.py`

```python
canonical = normalize_ingredient(text)
groups = tuple(
    group for group in RISKY_GROUPS
    if _matches_group(group, canonical)
)
```

Jelaskan: setiap bahan dicek dengan nama standar. Bahan berisiko tidak boleh ikut pencocokan. Kalau dihapus, bahan seperti `keong` bisa masuk rekomendasi.

### Potongan 3 — `main.py`

```python
detail_button.size_hint_y = None
detail_button.height = dp(40)
```

Jelaskan: ini perbaikan error tombol tidak bisa diklik. Kalau dihapus, tinggi tombol bisa jadi 0 lagi.

Lalu tunjukkan:

```python
result = recommend_with_fallback(self.ingredients)
```

Jelaskan: katalog diprioritaskan, template hanya fallback.

### Konsep Python yang dipakai

- variabel dan tipe data: list, dict, tuple;
- percabangan: `if`, `else`, `continue`;
- perulangan: `for`;
- fungsi: `recommend_recipes`, `check_ingredient`, `render_recipe`;
- list/dictionary: data resep dan hasil rekomendasi;
- library: `unittest`, `re`, `dataclasses`, Kivy.

---

## Bagian 7 — Pemanfaatan AI (±1,5 menit)

Tampilkan `AI_LOG.md`.

Jelaskan:

- AI yang dipakai: OpenCode AI untuk coding, Gemini untuk gambar logo.
- Contoh prompt: ”cara memperbaiki tombol detail masakan”.
- AI membantu merancang modul dan test, tetapi aku yang memutuskan aturan dan menguji.
- Contoh yang aku ubah: popup gelap saya ubah jadi terang; tombol di dalam kartu saya pindah ke bawah panel.
- Yang aku pelajari: AI bisa salah, jadi harus dicek dan diuji.

---

## Bagian 8 — Debugging (±1,5 menit)

### Error 1 — Tombol tidak bisa diklik

- Perilaku: tombol `Lihat Detail Masakan` terlihat tapi tidak merespons.
- Penyebab: tinggi tombol menjadi 0 karena `size_hint_y` tidak diatur di layout vertikal.
- Cara menelusuri: mencetak ukuran child di Kivy, melihat `Button [1122.5, 0.0]`.
- Perbaikan:

```python
detail_button.size_hint_y = None
detail_button.height = dp(40)
```

- Hasil: tombol bisa diklik dan popup muncul.

### Error 2 — Popup tampak hitam

- Perilaku: popup terbuka tapi background gelap dan teks sulit dibaca.
- Penyebab: background bawaan Kivy bersifat gelap.
- Perbaikan:

```python
popup = Popup(
    title=recipe["name"],
    title_color=TEXT,
    separator_color=GREEN,
    background="",
    background_color=SURFACE,
)
```

- Hasil: popup mengikuti warna MenuKu.

---

## Bagian 9 — Challenge Keaslian (±2–3 menit, wajah + layar, tanpa potong)

Pilih: **Challenge nomor 8 — Jadikan Fungsi**.

Sebutkan di depan kamera:

”Saya memilih challenge nomor 8, Jadikan Fungsi.”

Data uji baru (jangan pakai data dari demo):

```text
bayam, bawang putih, garam
```

Langkah yang dilakukan langsung di kamera:

1. Buka `main.py`, tunjukkan bagian yang membuat teks daftar bahan di popup.
2. Ambil potongan yang berulang, misalnya pembuatan blok:

```python
content.add_widget(self.label(
    "BAHAN TERSEDIA",
    size=sp(12),
    color=GREEN,
    bold=True,
    height=dp(22),
))
```

3. Buat fungsi kecil:

```python
def section_label(self, text):
    return self.label(
        text,
        size=sp(12),
        color=GREEN,
        bold=True,
        height=dp(22),
    )
```

4. Panggil fungsi itu untuk tiga bagian:

```python
content.add_widget(self.section_label("BAHAN TERSEDIA"))
content.add_widget(self.section_label("BAHAN YANG KURANG"))
content.add_widget(self.section_label("LANGKAH MEMASAK"))
```

5. Jalankan aplikasi dengan data uji baru dan buktikan tampilan tetap sama.

Jelaskan sambil bekerja: fungsi mengurangi duplikasi, parameter `text` membuatnya bisa dipakai ulang, dan hasil harus tetap sama.

Catatan: challenge ini **tidak boleh** bertanya ke AI dan tidak boleh dipotong dari rekaman.

---

## Bagian 10 — Repository GitHub (±1 menit, rekam layar)

Tampilkan:

- URL: https://github.com/isatkjsmeksa25/Isa_16_MyProject
- struktur folder: modul Python, `menuku-web/`, `tests/`, `docs/`, `AI_LOG.md`;
- README yang sudah interaktif;
- menu Commits để menunjukkan proses bertahap;
- folder `docs/screenshots/`;
- halaman Settings > Collaborators dan screenshot bukti undangan guru.

Jelaskan singkat tiap bagian.

---

## Bagian 11 — Refleksi dan Penutup (±1 menit, wajah tampil)

Jawab singkat:

- Paling banyak dipelajari: cara merancang aplikasi bertahap dan menjaga test tetap lulus.
- Kekurangan sekarang: Android/iOS belum dibuat, dan web masih butuh internet untuk API.
- Kalau ada waktu: build APK Android dan menambah lebih banyak resep.
- Kalau mengulang: akan membuat flowchart dan test lebih awal.

Tutup:

”Terima kasih kepada Ibu Guru atas bimbingannya. Mohon maaf apabila ada kekurangan. Wassalamualaikum.”

---

## Ceklis sebelum rekam

- [ ] Durasi 12–18 menit.
- [ ] Wajah di pembukaan, challenge, penutup.
- [ ] Urutan 11 bagian sesuai juknis.
- [ ] Demo dan challenge tidak dipotong.
- [ ] 3 potongan kode dijelaskan.
- [ ] Contoh prompt AI ditampilkan.
- [ ] 2 kasus debugging dijelaskan.
- [ ] Challenge nomor 8 disebut dan dikerjakan langsung.
- [ ] Repo berisi program, README, docs, AI_LOG, commit bertahap.
- [ ] Guru sudah diundang sebagai collaborator.
- [ ] Tautan video dan repo bisa dibuka dari akun lain.
