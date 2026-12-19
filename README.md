# Simulator Transformasi Geometri 2D

Proyek Akhir Mata Kuliah **Aljabar Matriks (2 SKS)**  
Program Studi Teknologi Informasi — Politeknik Caltex Riau (PCR)

**Disusun oleh:** Nama :**Amelia Khairunnisa** (Nim : **2555301214**)  
**Alternatif Proyek:** Proyek 5 — Simulator Transformasi Geometri 2D

## Deskripsi Proyek
Aplikasi web interaktif berbasis **Streamlit** untuk memvisualisasikan efek transformasi matriks 2×2 terhadap objek geometri 2D (Huruf F, Segitiga, Persegi, dan titik kustom). Aplikasi ini menerapkan minimal dua algoritma inti secara manual tanpa *built-in solver*.

## Penerapan 7 Materi Aljabar Matriks
1. **Dasar-dasar Matriks:** Representasi objek sebagai matriks 2×n, operasi transpose, dan perkalian matriks manual (`kali_matriks_manual`).
2. **Determinan:** Perhitungan `det(A)` secara manual (`determinan_2x2_manual`) untuk analisis faktor skala luas, orientasi, dan kondisi singular (`det = 0`).
3. **Operasi Baris Elementer (OBE):** Langkah eliminasi Gauss manual (`obe_2x2_manual`) untuk menentukan *rank* matriks.
4. **Sistem Persamaan Linier (SPL):** Transformasi balik (`A·x = b`) untuk mencari koordinat titik asal.
5. **Ruang Vektor:** Visualisasi vektor basis standar (`e1, e2`) dan hasil transformasinya (`Ae1, Ae2`).
6. **Nilai & Vektor Eigen:** Perhitungan pasangan `(λ, v)`, plot perbandingan arah `v` vs `A·v`, serta verifikasi numerik `A·v ≈ λ·v`.
7. **Transformasi Linier:** Rotasi, refleksi, scaling, shear, proyeksi singular (`det = 0`), dan input matriks 2×2 kustom.

## Cara Menjalankan Aplikasi (Lokal)
1. Clone atau download repositori ini.
2. Pastikan Python sudah terinstal, lalu instal library yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
