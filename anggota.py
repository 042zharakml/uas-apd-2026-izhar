from prettytable import PrettyTable
from colorama import Fore, Style

from data import (
    data_anggota,
    data_pembayaran_kas,
    simpan_data_pembayaran_kas,
    simpan_data_anggota,
    cari_index_anggota
)
from tampilan import (
    clear,
    header,
    pilih_menu,
    input_nim,
    input_nama,
    konfirmasi,
    tombol_kembali
)

def tampilkan_tabel_anggota():
    tabel = PrettyTable()
    tabel.field_names = [
        Fore.YELLOW + "No",
        "NIM",
        "Nama" + Style.RESET_ALL
    ]
    tabel.align = "l"
    nomor = 1
    for anggota in data_anggota:
        tabel.add_row([nomor, anggota["nim"], anggota["nama"]])
        nomor += 1
    print(tabel)


def hitung_pembayaran(nim):
    jumlah = 0
    for p in data_pembayaran_kas:
        if p["nim"] == nim and not p.get("anggota_dihapus", False):
            jumlah += 1
    return jumlah


def pilih_anggota(pesan):
    tampilkan_tabel_anggota()
    print("Ketik 0 untuk batal.")
    while True:
        nim = input_nim(pesan)
        if nim is None:
            return None
        index = cari_index_anggota(nim)
        if index == -1:
            print("Anggota dengan NIM tersebut tidak ditemukan!")
        else:
            return index


def tambah_anggota():
    clear()
    header()
    print("\n=== TAMBAH ANGGOTA ===")
    print("Ketik 0 untuk batal.\n")

    while True:
        nim = input_nim("Masukkan NIM  : ")
        if nim is None:
            return
        if cari_index_anggota(nim) != -1:
            print("NIM sudah terdaftar!")
        else:
            break
    nama = input_nama("Masukkan Nama : ")
    if nama is None:
        return
    data_anggota.append({
        "nim": nim,
        "nama": nama.title()
    })
    simpan_data_anggota()
    print(f"\nAnggota {nama.title()} berhasil ditambahkan!")
    tombol_kembali()

def lihat_anggota():
    clear()
    header()
    print("\n=== DAFTAR ANGGOTA ===")

    if len(data_anggota) == 0:
        print("\nBelum ada data anggota.")
    else:
        tampilkan_tabel_anggota()
        print(f"Total anggota: {len(data_anggota)}")
    tombol_kembali()

def edit_anggota():
    clear()
    header()
    print("\n=== EDIT ANGGOTA ===")

    if len(data_anggota) == 0:
        print("\nBelum ada data anggota.")
        tombol_kembali()
        return
    index = pilih_anggota("Masukkan NIM anggota yang ingin diedit: ")
    if index is None:
        return
    anggota = data_anggota[index]
    nim_lama = anggota["nim"]

    print(f"\nData saat ini -> NIM: {anggota['nim']} | Nama: {anggota['nama']}")
    pilihan = pilih_menu(
        "Pilih data yang ingin diedit:",
        ["Edit NIM", "Edit Nama", "Edit NIM dan Nama"],
        teks_kembali="Batal"
    )

    if pilihan is None:
        return

    nim_baru = nim_lama
    nama_baru = anggota["nama"]

    if pilihan == "Edit NIM" or pilihan == "Edit NIM dan Nama":
        print("\nKetik 0 untuk batal.")
        while True:
            nim_baru = input_nim("Masukkan NIM baru  : ")
            if nim_baru is None:
                return
            index_nim = cari_index_anggota(nim_baru)
            if index_nim != -1 and index_nim != index:
                print("NIM sudah dipakai anggota lain!")
            else:
                break
    if pilihan == "Edit Nama" or pilihan == "Edit NIM dan Nama":
        print("\nKetik 0 untuk batal.")
        nama_baru = input_nama("Masukkan nama baru : ")

        if nama_baru is None:
            return

        nama_baru = nama_baru.title()

    if not konfirmasi("Simpan perubahan?"):
        print("\nPerubahan dibatalkan.")
        tombol_kembali()
        return

    anggota["nim"] = nim_baru
    anggota["nama"] = nama_baru

    if nim_baru != nim_lama:
        for p in data_pembayaran_kas:
            if p["nim"] == nim_lama and not p.get("anggota_dihapus", False):
                p["nim"] = nim_baru

    print("\nData anggota berhasil diperbarui!")
    simpan_data_anggota()
    tombol_kembali()

def hapus_anggota():
    clear()
    header()
    print("\n=== HAPUS ANGGOTA ===")

    if len(data_anggota) == 0:
        print("\nBelum ada data anggota.")
        tombol_kembali()
        return

    index = pilih_anggota("Masukkan NIM anggota yang ingin dihapus: ")

    if index is None:
        return

    anggota = data_anggota[index]
    jumlah = hitung_pembayaran(anggota["nim"])

    if jumlah > 0:
        print(f"\n{anggota['nama']} memiliki {jumlah} riwayat pembayaran kas.")
        print("Riwayat tidak dihapus, hanya ditandai sebagai anggota dihapus.")

    if konfirmasi(f"Yakin ingin menghapus {anggota['nama']} ({anggota['nim']})?"):
        for p in data_pembayaran_kas:
            if p["nim"] == anggota["nim"] and not p.get("anggota_dihapus", False):
                p["anggota_dihapus"] = True
                p["nama_anggota"] = anggota["nama"]

        data_anggota.pop(index)
        simpan_data_anggota()
        print("\nAnggota berhasil dihapus!")
    else:
        print("\nPenghapusan dibatalkan.")
    tombol_kembali()