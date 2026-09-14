# Simulasi Algoritma Penggantian Cache Memory

Repositori ini berisi *source code* Python untuk simulasi komputasional guna mengevaluasi interaksi langsung antara fungsi pemetaan dan algoritma penggantian *cache* (LRU, FIFO, LFU, Random). 

Kode ini merupakan instrumen pendukung untuk artikel Jurnal Komputasi berjudul:
**"Analisis Fungsi Pemetaan dan Algoritma Penggantian Cache Memory"**[cite: 1, 2]

## Deskripsi Simulasi
Sistem simulasi ini dibangun menggunakan paradigma *Object-Oriented Programming* (OOP) murni dengan bahasa pemrograman Python tanpa dependensi *library* eksternal. Simulasi dirancang pada tingkat abstraksi blok untuk meniru perilaku *cache memory* dengan spesifikasi berikut:
* **Ukuran Cache:** 32 baris (*lines/slots*)
* **Memori Utama:** 128 alamat[cite: 2]
* **Jumlah Akses:** 2.000 akses memori per siklus uji[cite: 2]
* **Pengulangan:** 100 kali iterasi (*Monte Carlo averaging*)[cite: 2]
* **Skenario Beban Kerja:** *Sequential*, *Looping*, dan *Mixed*[cite: 2]

## Persyaratan Sistem
* Python 3.x (Diuji pada Python 3.14.3)[cite: 2]
* Tidak membutuhkan instalasi modul tambahan (*built-in standard library*)[cite: 2]

## Cara Penggunaan
Buka terminal atau *command prompt*, arahkan ke direktori tempat *file* ini disimpan, lalu jalankan perintah berikut:

```bash
python aok.py
