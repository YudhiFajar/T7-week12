# Tugas 6 - Visualisasi Data

**Nama:** Yudhi Fajar Pratama  
**NIM:** F1D02310142

## Deskripsi Tugas

Aplikasi Dashboard Visualisasi Data menggunakan PySide6 dan Matplotlib. Dashboard ini menampilkan analisis data penjualan supermarket untuk membantu pengambilan keputusan bisnis.

## Dataset

Dataset yang digunakan adalah **Supermarket Sales Dataset**.

- **Sumber:** [Kaggle - Supermarket Sales](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales)
- **Deskripsi:** Dataset ini berisi data transaksi penjualan historis dari sebuah perusahaan supermarket yang beroperasi di tiga cabang berbeda selama periode tiga bulan.
- **Kolom Utama:**
  - `Branch`: Cabang supermarket (A, B, C).
  - `City`: Lokasi kota.
  - `Product line`: Kategori produk (Electronic accessories, Fashion accessories, dll).
  - `Total`: Total nilai transaksi.
  - `Rating`: Penilaian kepuasan pelanggan.

## Fitur Utama

1. **Raw Data Table:** Menampilkan data mentah dalam `QTableWidget` dengan fitur resize kolom.
2. **Visualisasi Interaktif:**
   - **Bar Chart:** Menampilkan Total Penjualan berdasarkan Kategori Produk.
   - **Pie Chart:** Menampilkan Distribusi Penjualan berdasarkan Kota.
3. **Filter:** Filter data berdasarkan Cabang (Branch A, B, atau C) untuk melihat analisis spesifik cabang.
4. **Summary Stats:** Menampilkan ringkasan total transaksi, total penjualan, dan rata-rata rating secara real-time.
5. **Export & Refresh:** Fitur untuk memuat ulang data dan mengekspor chart ke format PNG.

## Cara Menjalankan

1. Pastikan dependensi terinstal:
   ```bash
   pip install PySide6 pandas matplotlib
   ```
2. Jalankan aplikasi:
   ```bash
   python dashboard.py
   ```

## Hasil Visualisasi

![Dashboard Screenshot](screenshot.png)
