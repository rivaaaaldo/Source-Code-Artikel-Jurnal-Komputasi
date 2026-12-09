# Simulasi Cache Memory — Artikel Jurnal Komputasi

Repositori ini berisi kode sumber simulasi untuk penelitian mengenai pengaruh algoritma penggantian cache (*cache replacement algorithm*) dan fungsi pemetaan (*mapping function*) terhadap *hit rate*, *miss rate*, dan *Average Memory Access Time* (AMAT).

Penelitian dibagi menjadi dua tahap simulasi:

- **Tahap 1:** Membandingkan algoritma penggantian cache LRU, FIFO, LFU, dan Random.
- **Tahap 2:** Membandingkan fungsi pemetaan Direct Mapping, 4-Way Set-Associative, dan Fully Associative dengan algoritma LFU.

## Struktur Repositori

```text
Source-Code-Artikel-Jurnal-Komputasi/
│
├── README.md
├── aok.py
└── simulasi_tahap2.py
```

| File | Keterangan |
|---|---|
| `aok.py` | Kode simulasi Tahap 1 |
| `simulasi_tahap2.py` | Kode simulasi Tahap 2 |

## Persyaratan

- Python 3.14.3 (versi yang digunakan saat pengujian).
- Tidak memerlukan instalasi pustaka eksternal. Kode menggunakan pustaka bawaan Python.

## Tahap 1 — Algoritma Penggantian Cache

Tahap 1 membandingkan empat algoritma penggantian cache:

1. **LRU (Least Recently Used):** Mengganti data yang paling lama tidak digunakan.
2. **FIFO (First In First Out):** Mengganti data yang pertama kali dimasukkan ke cache.
3. **LFU (Least Frequently Used):** Mengganti data dengan frekuensi akses paling rendah.
4. **Random:** Memilih data yang akan diganti secara acak.

### Parameter Simulasi

| Parameter | Nilai |
|---|---:|
| Kapasitas cache | 32 baris |
| Ruang alamat memori | 128 alamat |
| Jumlah akses per pengujian | 2.000 |
| Jumlah pengulangan | 100 |
| Pola akses | Sequential, Looping, Mixed |

### Menjalankan Tahap 1

Buka terminal pada direktori repositori, kemudian jalankan:

```bash
python aok.py
```

## Tahap 2 — Fungsi Pemetaan Cache

Tahap 2 membandingkan tiga fungsi pemetaan cache:

1. **Direct Mapping:** Setiap blok memori hanya dapat ditempatkan pada satu baris cache tertentu.
2. **4-Way Set-Associative:** Cache dibagi menjadi beberapa set, dengan empat jalur (*way*) pada setiap set.
3. **Fully Associative:** Setiap blok memori dapat ditempatkan pada baris cache mana pun.

Algoritma LFU digunakan sebagai kebijakan penggantian pada skema yang memerlukan pemilihan victim.

### Parameter Simulasi

| Parameter | Nilai |
|---|---:|
| Kapasitas cache | 32 baris |
| Jumlah set pada 4-Way | 8 set |
| Jumlah way per set | 4 way |
| Jumlah akses per pengujian | 2.000 |
| Jumlah pengulangan | 100 |
| Pola akses | Mixed |
| Algoritma penggantian | LFU |
| Seed | 0–99 |

Pola akses Mixed menggunakan tiga kelompok probabilitas:

- 40% akses pada alamat 0–15.
- 35% akses pada blok alamat yang bergeser setiap delapan posisi.
- 25% akses pada alamat acak dalam rentang 0–127.

Ketiga skema pemetaan menggunakan urutan referensi yang sama pada setiap pengulangan agar hasil perbandingan lebih konsisten.

### Menjalankan Tahap 2

Jalankan perintah berikut pada terminal:

```bash
python simulasi_tahap2.py
```

### Hasil Simulasi Tahap 2

Berikut hasil rata-rata dari 100 pengulangan simulasi:

| Fungsi Pemetaan | Hit Rate | Miss Rate | Std Dev |
|---|---:|---:|---:|
| Direct Mapping | 50,88% | 49,12% | 1,1900 |
| 4-Way Set-Associative | 61,86% | 38,14% | 1,1156 |
| Fully Associative | 62,55% | 37,45% | 1,2326 |

*Std Dev* merupakan simpangan baku populasi dari hasil hit rate pada 100 pengulangan.

## Perhitungan Average Memory Access Time (AMAT)

AMAT dihitung menggunakan persamaan:

\[
AMAT = t_{hit} + (Miss\ Rate \times t_{penalti})
\]

Dengan asumsi parameter:

- Waktu akses cache (*hit time*) = 2 siklus.
- Penalti miss (*miss penalty*) = 200 siklus.

Hasil perhitungan:

| Fungsi Pemetaan | AMAT |
|---|---:|
| Direct Mapping | 100,24 siklus |
| 4-Way Set-Associative | 78,28 siklus |
| Fully Associative | 76,90 siklus |

Nilai waktu akses dan penalti tersebut merupakan asumsi simulasi, bukan hasil pengukuran langsung pada perangkat keras.

## Catatan Reproduksibilitas

Kode Tahap 1 merupakan kode sumber yang digunakan pada simulasi algoritma penggantian cache.

Kode Tahap 2 merupakan **rekonstruksi implementasi simulasi** yang disusun untuk membandingkan tiga fungsi pemetaan cache. Kode asli Tahap 2 dari pelaksanaan sebelumnya tidak ditemukan dalam repositori. Oleh karena itu, hasil yang disajikan pada bagian Tahap 2 merupakan hasil eksekusi kode rekonstruksi yang tersedia di repositori ini.

Repositori ini disediakan agar proses simulasi dapat diperiksa dan dijalankan kembali secara terbuka.

## Lisensi

Kode dalam repositori ini disediakan untuk keperluan akademik, penelitian, dan pembelajaran.
