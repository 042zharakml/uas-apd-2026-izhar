from data import *
from transaksi import *
from tampilan import *

from prettytable import PrettyTable
from colorama import Fore, Style

def laporan_keuangan():
    clear()
    print("=== LAPORAN KEUANGAN OUR CASH ===")

    pemasukan_kas = 0
    pemasukan_umum = 0
    pengeluaran_umum = 0

    for trx in data_transaksi:
        if trx["jenis"].lower() == "kas":
            pemasukan_kas += trx["nominal"]

        elif trx["jenis"].lower() == "umum":
            if trx["tipe"] == "Pemasukan":
                pemasukan_umum += trx["nominal"]
            elif trx["tipe"] == "Pengeluaran":
                pengeluaran_umum += trx["nominal"]

    tabel_saldo = PrettyTable()
    tabel_saldo.field_names = [Fore.YELLOW + "Keterangan", "Nominal" + Style.RESET_ALL]
    tabel_saldo.align = "l"
    
    anggota_aktif = sum(1 for a in data_anggota if a.get("status", "aktif") == "aktif")
    anggota_nonaktif = len(data_anggota) - anggota_aktif
    tabel_saldo.add_row(["Jumlah Anggota", f"{anggota_aktif} aktif ({anggota_nonaktif} tidak aktif)"])
    tabel_saldo.add_row(["Pemasukan Kas", f"Rp{int(pemasukan_kas)}"])
    tabel_saldo.add_row(["Pemasukan Umum", f"Rp{int(pemasukan_umum)}"])
    tabel_saldo.add_row(["Pengeluaran Umum", f"Rp{int(pengeluaran_umum)}"])
    tabel_saldo.add_row(["Total Saldo Akhir", f"Rp{int(hitung_saldo())}"])

    print(tabel_saldo)

    print("\n=== STATUS PEMBAYARAN KAS ===")
    tabel_kas = PrettyTable()
    tabel_kas.field_names = [Fore.YELLOW + "Minggu", "Sudah Lunas", "Belum Lunas" + Style.RESET_ALL]
    tabel_kas.align = "l"

    for minggu in range(1, JUMLAH_MINGGU + 1):
        jumlah_lunas = 0
        wajib_bayar = 0

        for anggota in data_anggota:
            status = anggota.get("status", "aktif")
            batas = anggota.get("minggu_keluar", JUMLAH_MINGGU) if status == "tidak aktif" else JUMLAH_MINGGU

            if minggu <= batas:
                wajib_bayar += 1
                if hitung_kas_terbayar(anggota["nim"], minggu) >= NOMINAL_KAS:
                    jumlah_lunas += 1

        belum_lunas = wajib_bayar - jumlah_lunas
        tabel_kas.add_row([f"Minggu {minggu}", f"{jumlah_lunas} orang", f"{belum_lunas} orang"])
    
    print(tabel_kas)
    tombol_kembali()