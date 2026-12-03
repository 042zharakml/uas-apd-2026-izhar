# Our Cash

Program sederhana untuk mengelola anggota, transaksi kas, dan laporan keuangan.

## Menjalankan program

Pastikan Python sudah terpasang, lalu buka terminal di folder proyek dan jalankan:

```bash
pip install inquirer prettytable colorama
python main.py
```

Pilih menu dengan tombol panah, lalu tekan Enter.

## Alur penggunaan

1. Masuk ke **Anggota** lalu pilih **Tambah Anggota**. Isi NIM (3 angka) dan nama. Anggota perlu didaftarkan sebelum pembayaran kas dicatat.
2. Masuk ke **Transaksi** lalu pilih **Tambah Transaksi**:
   - Pilih **Kas** untuk mencatat iuran anggota. Masukkan tanggal, NIM, dan minggu yang dibayar. Iuran kas Rp5.000 per minggu.
   - Pilih **Umum** untuk mencatat pemasukan atau pengeluaran lain. Pilih tipenya, lalu isi tanggal, nominal, dan keterangan.
3. Buka **Laporan Keuangan** untuk melihat saldo dan status pembayaran kas. Riwayat transaksi bisa dilihat lewat **Transaksi** → **Lihat Transaksi**.
4. Pilih **Keluar Program** jika sudah selesai.

Data anggota dan transaksi tersimpan di file JSON dalam folder proyek. Jangan hapus file `data_anggota.json`, `data_pembayaran_kas.json`, atau `data_transaksi.json` kalau datanya masih ingin dipakai.
