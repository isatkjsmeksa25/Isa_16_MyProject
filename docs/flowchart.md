# Flowchart MenuKu

Diagram alur utama aplikasi MenuKu, dari input bahan sampai hasil rekomendasi.

```mermaid
flowchart TD
    A[Mulai] --> B[Input bahan]
    B --> C[Bersihkan duplikat]
    C --> D[Normalisasi huruf, spasi, dan alias]
    D --> E[check_ingredients: cek keamanan]
    E --> F{only_risky?}

    F -- Ya --> G[Tampilkan ONLY_RISKY_MESSAGE]
    G --> Z[Selesai]

    F -- Tidak --> H[matchable_ingredients: buang bahan berisiko]
    H --> I[recommend_recipes: katalog]
    I --> J{Ada rekomendasi katalog?}

    J -- Ya --> K[Tampilkan rekomendasi katalog]
    J -- Tidak --> L[recommend_template_recipes]

    L --> M{Ada rekomendasi template?}
    M -- Ya --> N[Tampilkan IDE MASAKAN ALTERNATIF]
    M -- Tidak --> O[Pesan: belum ada menu cocok]
    O --> Z

    K --> P[Render kartu: nama, bahan cocok, bahan kurang]
    N --> P

    P --> Q[Tombol Lihat Detail Masakan]
    Q --> R[Popup: bahan tersedia, kurang, opsional, langkah]
    R --> S[Tombol Tutup]
    S --> Z

    P --> T[Menu Acak]
    T --> U[Pilih acak dari hasil valid]
    U --> Z
```

## Ringkasan percabangan

| Kondisi | Keputusan |
|---|---|
| Semua bahan berisiko | Tampilkan pesan keamanan, tanpa resep |
| Ada bahan aman + katalog cocok | Tampilkan rekomendasi katalog |
| Katalog kosong + template cocok | Tampilkan rekomendasi alternatif |
| Katalog dan template kosong | Tampilkan pesan tidak ada menu cocok |
| Input kosong | Tampilkan pesan tambahkan bahan |

## Percabangan penting di kode

```python
if not self.ingredients:
    self.show_message("Tambahkan bahan makanan terlebih dahulu.")
    return
```

```python
if result.only_risky:
    self.show_message(result.message or ONLY_RISKY_MESSAGE)
    return
```

```python
if not result:
    self.show_message(
        "Belum ada menu yang cocok dengan bahan tersedia. "
        "Coba tambahkan bahan lain."
    )
    return
```
