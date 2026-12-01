import inquirer
from os import system, name
from prettytable import PrettyTable
from colorama import Fore, Style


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


# fungsi buat nampilin menu pilihan pakai tombol panah atas/bawah dari inquirer
# teks_kembali bisa disesuaikan tiap menu ("Kembali ke Menu Utama", "Keluar Program", atau None)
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


# fungsi buat minta input teks umum (seperti keterangan atau kata kunci pencarian)
def input_teks(pesan):
    while True:
        nilai = input(pesan).strip()

        if nilai == "0":
            return None

        if nilai == "":
            print("Input tidak boleh kosong!")
        else:
            return nilai


# fungsi buat validasi input nim (wajib angka saja, tetap disimpan sebagai string)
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

            return nilai

        except ValueError as e:
            print(e)


# fungsi buat validasi input nama (wajib huruf dan spasi saja, tanpa angka atau simbol)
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


# fungsi buat minta input angka uang dan validasi biar nggak huruf atau minus
def input_nominal(pesan):
    while True:
        nilai = input(pesan).strip()

        if nilai == "0":
            return None

        try:
            nominal = float(
                nilai.replace(".", "").replace(",", ".")
            )

            if nominal > 0:
                return nominal

            print("Nominal harus lebih dari 0!")

        except ValueError:
            print("Nominal harus berupa angka!")


# fungsi buat nampilin pilihan konfirmasi ya/tidak (tanpa tombol kembali tambahan)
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


# fungsi sederhana buat nahan layar sebelum balik ke menu sebelumnya
def tombol_kembali():
    input("\nTekan Enter untuk kembali...")


# fungsi buat nampilin daftar angka minggu dan minta user milih nomor minggunya
def input_minggu(jumlah_minggu):
    print("\nDAFTAR MINGGU")

    for i in range(1, jumlah_minggu + 1):
        print(i, end=" ")

    print("\nKetik 0 untuk kembali ke menu utama.")

    while True:
        pilihan = input("Pilih minggu: ")

        if pilihan == "0":
            return None

        try:
            minggu = int(pilihan)

            if minggu >= 1 and minggu <= jumlah_minggu:
                return minggu
            else:
                print("Minggu tidak tersedia!")

        except ValueError:
            print("Masukkan nomor minggu yang benar!")


# fungsi buat nampilin menu utama pakai PrettyTable + inquirer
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