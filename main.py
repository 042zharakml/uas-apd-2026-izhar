from anggota import (
    tambah_anggota,
    lihat_anggota,
    edit_anggota,
    hapus_anggota
)

from transaksi import (
    tambah_transaksi,
    lihat_transaksi,
    edit_transaksi,
)

from laporan import laporan_keuangan
from tampilan import *
from prettytable import PrettyTable
from colorama import Fore, Style

def menu_anggota():
    while True:
        clear()

        tabel_menu = PrettyTable()
        tabel_menu.field_names = [Fore.YELLOW + "No", "Menu" + Style.RESET_ALL]
        tabel_menu.align = "l"

        tabel_menu.add_row(["1", "Tambah Anggota"])
        tabel_menu.add_row(["2", "Lihat Anggota"])
        tabel_menu.add_row(["3", "Edit Anggota"])
        tabel_menu.add_row(["4", "Hapus Anggota"])
        tabel_menu.add_row(["5", "Kembali ke Menu Utama"])

        print("\n=== MENU ANGGOTA ===")
        print(tabel_menu)

        pilihan = pilih_menu(
            "Pilih menu anggota",
            ["Tambah Anggota", "Lihat Anggota", "Edit Anggota", "Hapus Anggota"],
            teks_kembali="Kembali ke Menu Utama"
        )

        if pilihan == "Tambah Anggota":
            tambah_anggota()
        elif pilihan == "Lihat Anggota":
            lihat_anggota()
        elif pilihan == "Edit Anggota":
            edit_anggota()
        elif pilihan == "Hapus Anggota":
            hapus_anggota()
        elif pilihan is None:
            return

def menu_transaksi():
    while True:
        clear()

        tabel_menu = PrettyTable()
        tabel_menu.field_names = [Fore.YELLOW + "No", "Menu" + Style.RESET_ALL]
        tabel_menu.align = "l"

        tabel_menu.add_row(["1", "Tambah Transaksi"])
        tabel_menu.add_row(["2", "Lihat Transaksi"])
        tabel_menu.add_row(["3", "Edit Transaksi"])
        tabel_menu.add_row(["4", "Kembali ke Menu Utama"])

        print("\n=== MENU TRANSAKSI ===")
        print(tabel_menu)

        pilihan = pilih_menu(
            "Pilih menu transaksi",
            ["Tambah Transaksi", "Lihat Transaksi", "Edit Transaksi"],
            teks_kembali="Kembali ke Menu Utama"
        )

        if pilihan == "Tambah Transaksi":
            tambah_transaksi()
        elif pilihan == "Lihat Transaksi":
            lihat_transaksi()
        elif pilihan == "Edit Transaksi":
            edit_transaksi()
        elif pilihan is None:
            return

def main():
    try:
        while True:
            clear()    
            tabel_menu = PrettyTable()
            tabel_menu.field_names = [Fore.YELLOW + "No", "Menu" + Style.RESET_ALL]
            tabel_menu.align = "l"
        
            tabel_menu.add_row(["1", "Anggota"])
            tabel_menu.add_row(["2", "Transaksi"])
            tabel_menu.add_row(["3", "Laporan Keuangan"])
            tabel_menu.add_row(["4", "Keluar Program"])
        
            print("\n=== OUR CASH ===")
            print(tabel_menu)
        
            pilihan = pilih_menu(
                "Pilih menu:",
                ["Anggota", "Transaksi", "Laporan Keuangan"],
                teks_kembali="Keluar Program"
            )

            if pilihan == "Anggota":
                menu_anggota()

            elif pilihan == "Transaksi":
                menu_transaksi()

            elif pilihan == "Laporan Keuangan":
                laporan_keuangan()

            elif pilihan is None:
                clear()
                print("=" * 50)
                print("TERIMA KASIH TELAH MENGGUNAKAN OUR CASH")
                print("=" * 50)
                break

    except (KeyboardInterrupt, EOFError):
        clear()
        print("\n" + "=" * 50)
        print("PROGRAM DIHENTIKAN OLEH PENGGUNA")
        print("TERIMA KASIH TELAH MENGGUNAKAN OUR CASH")
        print("=" * 50)

main()