import inquirer
from os import system, name
from datetime import datetime
from prettytable import PrettyTable
from colorama import Fore, Style
from data import MULAI_KAS

def clear():
    if name == "nt":
        system("cls")
    else:
        system("clear")
        
def header():
    print("=" * 65)
    print("OUR CASH".center(65))
    print("SISTEM PENGELOLAAN KAS".center(65))
    print("=" * 65)

def tombol_kembali():
    input("\nTekan Enter untuk kembali...")

def pilih_menu(pesan, pilihan, teks_kembali="Kembali ke Menu Utama"):
    daftar_pilihan = []

    for item in pilihan:
        daftar_pilihan.append(item)

    if teks_kembali is not None:
        daftar_pilihan.append(teks_kembali)

    while True:
        pertanyaan = [
            inquirer.List(
                "pilihan",
                message=pesan,
                choices=daftar_pilihan
            )
        ]

        jawaban = inquirer.prompt(pertanyaan)

        if jawaban is None:
            continue

        hasil = jawaban["pilihan"]

        if teks_kembali is not None and hasil == teks_kembali:
            return None

        return hasil

def input_teks(pesan):
    while True:
        nilai = input(pesan).strip()

        if nilai == "0":
            return None

        if nilai == "":
            print("Input tidak boleh kosong!")
        else:
            return nilai

def input_nim(pesan):
    while True:
        try:
            nilai = input(pesan).strip()

            if nilai == "0":
                return None

            if nilai == "":
                raise ValueError("NIM tidak boleh kosong!")

            elif not nilai.isdigit():
                raise ValueError("NIM hanya boleh berisi angka!")

            elif len(nilai) != 3:
                raise ValueError("NIM harus terdiri dari tepat 3 angka!")

            return nilai

        except ValueError as e:
            print(e)

def input_nama(pesan):
    while True:
        try:
            nilai = input(pesan).strip()

            if nilai == "0":
                return None

            if nilai == "":
                raise ValueError("Nama tidak boleh kosong!")

            elif not nilai.replace(" ", "").isalpha():
                raise ValueError("Nama hanya boleh berisi huruf dan spasi!")

            return nilai

        except ValueError as e:
            print(e)

def input_nominal(pesan, boleh_nol=False):
    while True:
        nilai = input(pesan).strip()

        if nilai.lower() == "x":
            return None

        try:
            nominal = float(
                nilai.replace(".", "").replace(",", ".")
            )

            if boleh_nol:
                if nominal >= 0:
                    return nominal
                print("Nominal tidak boleh kurang dari 0!")
            else:
                if nominal > 0:
                    return nominal
                print("Nominal harus lebih dari 0!")

        except ValueError:
            print("Nominal harus berupa angka (atau ketik 'x' untuk batal)!")

def input_tanggal(prompt="Masukkan tanggal (DD-MM-YYYY, Enter = hari ini): "):
    batas_awal = datetime.strptime(MULAI_KAS, "%d-%m-%Y").date()

    while True:
        teks = input(prompt).strip()

        if teks == "0":
            return None

        if teks == "":
            tanggal = datetime.now()
        else:
            try:
                tanggal = datetime.strptime(teks, "%d-%m-%Y")
            except ValueError:
                print("Format tanggal salah! Contoh: 25-12-2026\n")
                continue

        if tanggal.date() < batas_awal:
            print(f"Tanggal tidak boleh sebelum kas dimulai ({MULAI_KAS})!\n")
            continue

        if tanggal.date() > datetime.now().date():
            print("Tanggal tidak boleh lebih dari hari ini!\n")
            continue

        return tanggal.strftime("%d-%m-%Y")

def konfirmasi(pesan):
    pilihan = pilih_menu(
        pesan,
        ["Ya", "Tidak"],
        teks_kembali=None
    )

    if pilihan == "Ya":
        return True

    if pilihan == "Tidak":
        return False

    return None


def input_minggu(jumlah_minggu, minggu_lunas=None):
    info_lunas = minggu_lunas is not None
    if not info_lunas:
        minggu_lunas = set()

    if info_lunas and len(minggu_lunas) >= jumlah_minggu:
        print("\nSemua minggu sudah lunas!")
        input("Tekan Enter untuk kembali...")
        return None

    print("\nDAFTAR MINGGU")

    tabel = PrettyTable()
    tabel.field_names = ["Minggu", "Keterangan"]
    tabel.header = False

    for i in range(1, jumlah_minggu + 1):
        if i in minggu_lunas:
            keterangan = "Lunas"
        elif info_lunas:
            keterangan = "Belum lunas"
        else:
            keterangan = "-"
        tabel.add_row([i, keterangan])

    tabel.align = "l"
    print(tabel)

    print("Ketik 0 untuk kembali.")

    while True:
        pilihan = input("Pilih minggu: ").strip()

        if pilihan == "0":
            return None

        try:
            minggu = int(pilihan)

            if minggu < 1 or minggu > jumlah_minggu:
                print("Minggu tidak tersedia!")
            elif minggu in minggu_lunas:
                print("Minggu ini sudah lunas, pilih minggu lain!")
            else:
                return minggu

        except ValueError:
            print("Masukkan nomor minggu yang benar!")

def menu_utama():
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

    return pilih_menu(
        "Pilih menu:",
        ["Anggota", "Transaksi", "Laporan Keuangan"],
        teks_kembali="Keluar Program"
    )