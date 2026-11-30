# MenuKu

Aplikasi rekomendasi menu makanan berdasarkan bahan yang tersedia. Dibuat dengan Python dan Kivy, lalu dikembangkan juga menjadi web app PWA.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Kivy](https://img.shields.io/badge/UI-Kivy-green)
![Status](https://img.shields.io/badge/Status-selesai-brightgreen)
![Tests](https://img.shields.io/badge/Tests-78%20lulus-yellow)

> [!NOTE]
> MenuKu memberikan ide masakan berdasarkan bahan yang tersedia. Rekomendasi ini bukan jaminan keamanan pangan.

## Daftar Isi

- [Tampilan](#tampilan)
- [Tentang](#tentang)
- [Fitur Utama](#fitur-utama)
- [Arsitektur](#arsitektur)
- [Cara Menjalankan](#cara-menjalankan)
- [Cara Build Windows](#cara-build-windows)
- [Cara Menjalankan Pengujian](#cara-menjalankan-pengujian)
- [Versi Web PWA](#versi-web-pwa)
- [Cara Mengganti Screenshot](#cara-mengganti-screenshot)
- [Batasan](#batasan)
- [Lisensi](#lisensi)

## Tampilan

| Aplikasi Kivy | Detail resep | Web PWA |
|---|---|---|
| ![Tampilan hasil rekomendasi Kivy](docs/screenshots/kivy-hasil.png) | ![Detail resep Kivy](docs/screenshots/kivy-detail.png) | ![Tampilan web PWA](docs/screenshots/web-pwa.png) |

## Tentang

MenuKu membantu pengguna menemukan ide masakan dari bahan yang ada di dapur. Pengguna memasukkan bahan, lalu aplikasi:

1. menormalisasi nama bahan dan alias;
2. memeriksa bahan berisiko;
3. mencari resep dari katalog;
4. memakai template alternatif jika katalog tidak cocok;
5. menampilkan bahan yang kurang dan langkah memasak.

> [!TIP]
> Coba masukkan `nasi, telur, bawang putih` untuk melihat rekomendasi katalog, atau `brambang, tahu, tempe` untuk melihat normalisasi alias.

## Fitur Utama

- 🥘 Katalog berisi 25 resep rumahan Indonesia.
- 🧩 9 template alternatif sebagai fallback saat katalog kosong.
- 🔤 Normalisasi huruf, spasi, dan alias bahan.
- 🛡️ Pemeriksaan bahan berisiko seperti siput, ikan buntal, jamur liar, dan hewan liar.
- 🧠 Rekomendasi katalog dengan ranking deterministik.
- 🔄 Rekomendasi alternatif dari template berdasarkan bahan inti yang tersedia.
- 🪟 Tombol detail resep yang tetap berada di bawah panel hasil.
- 🎲 Menu Acak dari hasil rekomendasi yang valid.
- 🧪 78 unit test dengan `unittest`.

## Arsitektur

<details>
<summary><b>Lihat arsitektur modul</b></summary>

```text
recipe_data.py             # katalog 25 resep
ingredients.py             # normalisasi dan alias bahan
food_safety.py             # keamanan bahan berisiko
recommendation.py          # mesin rekomendasi katalog
recipe_templates.py        # template masakan alternatif
template_recommendation.py # fallback berbasis template
main.py                    # UI Kivy
tests/                     # unit test
menuku-web/                # versi web/PWA terpisah
```

Alur utama:

```text
input
  -> normalisasi + alias
  -> cek keamanan
  -> rekomendasi katalog
  -> fallback template bila kosong
  -> tampilkan hasil + detail resep
```

</details>

## Cara Menjalankan

1. Pastikan Python 3 terpasang.
2. Buat virtual environment:

   ```powershell
   python -m venv .venv
   ```

3. Aktifkan virtual environment:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Instal dependensi:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

5. Jalankan aplikasi:

   ```powershell
   .\.venv\Scripts\python.exe main.py
   ```

## Cara Build Windows

```powershell
.\.venv\Scripts\python.exe -m pip install pyinstaller
.\.venv\Scripts\pyinstaller --noconsole --onefile main.py
```

Hasilnya tersedia di:

```text
dist\main.exe
```

File `.exe` bisa dijalankan tanpa Python terpasang.

## Cara Menjalankan Pengujian

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -t . -v
```

Saat ini 78 tes lulus.

## Versi Web PWA

Versi web terpisah ada di folder `menuku-web` dan sudah di-deploy ke:

```text
https://isa-16-my-project.vercel.app
```

Cara menjalankan lokal:

```powershell
python menuku-web\api\index.py
```

Lalu buka `http://localhost:8000`.

## Cara Mengganti Screenshot

1. Ambil screenshot baru dari aplikasi.
2. Simpan di folder `docs/screenshots/` dengan nama yang sama, misalnya `kivy-hasil.png`.
3. Commit dan push perubahan ke GitHub.
4. Refresh halaman README di GitHub.
5. Jika nama file diganti, ubah juga baris:
   `![...](docs/screenshots/nama-baru.png)`

## Batasan

<details>
<summary><b>Lihat batasan proyek</b></summary>

- Versi Windows sudah bisa dijalankan langsung dari `.exe`.
- Versi Android membutuhkan Buildozer dan WSL/Linux.
- Versi iPhone membutuhkan macOS, Xcode, dan Apple Developer account.
- Rekomendasi bersifat ide masak, bukan jaminan keamanan pangan.
- Web/PWA membutuhkan koneksi internet untuk mengambil rekomendasi dari API.

</details>

## Lisensi

Proyek ini menggunakan MIT License. Lihat [LICENSE](LICENSE).
