from data import *
from transaksi import *
from tampilan import *

from prettytable import PrettyTable
from colorama import Fore, Style

# menampilkan ringkasan saldo keuangan dan rekap status pelunasan kas per minggu
def laporan_keuangan():
    clear()
    print("=== LAPORAN KEUANGAN OUR CASH ===")

    # inisialisasi variabel penampung untuk mengelompokkan nominal transaksi
    pemasukan_kas = 0
    pemasukan_umum = 0
    pengeluaran_umum = 0

    # ambil data data_transaksi terus pisahkan arus keuangan berdasarkan jenis dan tipenya
    for trx in data_transaksi:
        # akumulasi nominal pemasukan yang berasal dari iuran kas anggota
        if trx["jenis"].lower() == "kas":
            pemasukan_kas += trx["nominal"]
            
        # akumulasi arus kas operasional di luar iuran kas (pemasukan vs pengeluaran)
        elif trx["jenis"].lower() == "umum":
            if trx["tipe"] == "Pemasukan":
                pemasukan_umum += trx["nominal"]
            elif trx["tipe"] == "Pengeluaran":
                pengeluaran_umum += trx["nominal"]

    tabel_saldo = PrettyTable()
    tabel_saldo.field_names = [Fore.YELLOW + "Keterangan", "Nominal" + Style.RESET_ALL]
    tabel_saldo.align = "l"

    tabel_saldo.add_row(["Jumlah Anggota", f"{len(data_anggota)} orang"])
    tabel_saldo.add_row(["Pemasukan Kas", f"Rp{int(pemasukan_kas)}"])
    tabel_saldo.add_row(["Pemasukan Umum", f"Rp{int(pemasukan_umum)}"])
    tabel_saldo.add_row(["Pengeluaran Umum", f"Rp{int(pengeluaran_umum)}"])
    tabel_saldo.add_row(["Total Saldo Akhir", f"Rp{int(hitung_saldo())}"])

    print(tabel_saldo)

    print("\n=== STATUS PEMBAYARAN KAS ===")
    tabel_kas = PrettyTable()
    tabel_kas.field_names = [Fore.YELLOW + "Minggu", "Sudah Lunas", "Belum Lunas" + Style.RESET_ALL]
    tabel_kas.align = "l"

    # mengambil jumlah total anggota
    total_anggota = len(data_anggota)

    # perulangan mengecek setiap minggu (1 s.d. JUMLAH_MINGGU)
    for minggu in range(1, JUMLAH_MINGGU + 1):
        # reset penghitung anggota lunas menjadi 0 setiap memasuki iterasi minggu baru
        jumlah_lunas = 0

        # perulangan mengecek riwayat transaksi tiap anggota pada minggu tersebut
        for anggota in data_anggota:
            if hitung_kas_terbayar(anggota["nim"], minggu) >= NOMINAL_KAS:
                jumlah_lunas += 1

        # menghitung jumlah anggota yang belum lunas dari selisih total anggota aktif dan yang sudah lunas
        belum_lunas = total_anggota - jumlah_lunas

        tabel_kas.add_row([f"Minggu {minggu}", f"{jumlah_lunas} orang", f"{belum_lunas} orang"])

    print(tabel_kas)
    tombol_kembali()