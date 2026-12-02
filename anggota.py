from data import *
from tampilan import *
from transaksi import daftar_minggu_lunas, buat_tabel_kas_anggota

from prettytable import PrettyTable
from colorama import Fore, Style

def tampilkan_tabel_anggota(daftar=None):
    if daftar is None:
        daftar = data_anggota

    tabel = PrettyTable()
    tabel.field_names = [
        Fore.YELLOW + "No",
        "NIM",
        "Nama",
        "Minggu Lunas" + Style.RESET_ALL
    ]
    tabel.align = "l"

    nomor = 1
    for anggota in daftar:
        urutan_lunas = sorted(daftar_minggu_lunas(anggota["nim"]))

        if len(urutan_lunas) == 0:
            teks_minggu = "-"
        elif len(urutan_lunas) == JUMLAH_MINGGU:
            teks_minggu = "1, 2, 3, 4 (Lunas Semua)"
        else:
            teks_minggu = ", ".join(str(minggu) for minggu in urutan_lunas)

        tabel.add_row([nomor, anggota["nim"], anggota["nama"], teks_minggu])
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


# menampilkan detail biodata anggota, rincian minggu lunas/belum, dan riwayat transaksi kasnya
def detail_anggota():
    clear()
    header()
    print("\n=== DETAIL DATA ANGGOTA ===")

    index = pilih_anggota("Masukkan NIM anggota yang ingin dilihat detailnya: ")
    if index is None:
        return

    anggota = data_anggota[index]
    nim = anggota["nim"]
    minggu_lunas = sorted(daftar_minggu_lunas(nim))

    belum_lunas = []
    for minggu in range(1, JUMLAH_MINGGU + 1):
        if minggu not in minggu_lunas:
            belum_lunas.append(str(minggu))

    teks_lunas = ", ".join(str(m) for m in minggu_lunas) if len(minggu_lunas) > 0 else "-"
    teks_belum = ", ".join(belum_lunas) if len(belum_lunas) > 0 else "Tidak ada (Lunas semua)"

    total_bayar = len(minggu_lunas) * NOMINAL_KAS
    total_tunggakan = len(belum_lunas) * NOMINAL_KAS

    clear()
    header()
    print("\n=== DETAIL DATA ANGGOTA ===")

    tabel_info = PrettyTable()
    tabel_info.field_names = [Fore.YELLOW + "Keterangan", "Informasi" + Style.RESET_ALL]
    tabel_info.align = "l"

    tabel_info.add_row(["NIM", nim])
    tabel_info.add_row(["Nama Lengkap", anggota["nama"]])
    tabel_info.add_row(["Minggu Lunas", teks_lunas])
    tabel_info.add_row(["Minggu Belum Lunas", teks_belum])
    tabel_info.add_row(["Total Kas Dibayar", f"Rp{int(total_bayar)}"])
    tabel_info.add_row(["Sisa Tunggakan", f"Rp{int(total_tunggakan)}"])

    print(tabel_info)

    print("\n--- RIWAYAT TRANSAKSI KAS ANGGOTA ---")
    if len(minggu_lunas) == 0:
        print("Belum ada riwayat transaksi kas untuk NIM ini.")
    else:
        print(buat_tabel_kas_anggota(nim))

    tombol_kembali()

def search_anggota():
    clear()
    header()
    print("\n=== CARI DATA ANGGOTA ===")
    print("Ketik 0 untuk kembali.\n")

    kata_kunci = input_teks("Masukkan kata kunci (NIM atau Nama): ")
    if kata_kunci is None:
        return

    kata_kunci_kecil = kata_kunci.lower()
    hasil = []

    for anggota in data_anggota:
        if (kata_kunci_kecil in anggota["nim"].lower()
                or kata_kunci_kecil in anggota["nama"].lower()):
            hasil.append(anggota)

    print(f"\nHasil pencarian untuk '{kata_kunci}':")
    if len(hasil) == 0:
        print("Data anggota tidak ditemukan.")
    else:
        tampilkan_tabel_anggota(hasil)
        print(f"Ditemukan {len(hasil)} anggota.")

    tombol_kembali()


def lihat_anggota():
    while True:
        clear()
        header()
        print("\n=== DAFTAR ANGGOTA ===")

        if len(data_anggota) == 0:
            print("\nBelum ada data anggota.")
            tombol_kembali()
            return

        tampilkan_tabel_anggota()
        print(f"Total anggota: {len(data_anggota)}\n")

        pilihan = pilih_menu(
            "Pilih tindakan:",
            ["Lihat Detail Anggota", "Cari Anggota"],
            teks_kembali="Kembali ke Menu Anggota"
        )

        if pilihan == "Lihat Detail Anggota":
            detail_anggota()
        elif pilihan == "Cari Anggota":
            search_anggota()
        elif pilihan is None:
            return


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
        simpan_data_pembayaran_kas()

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
        simpan_data_pembayaran_kas()
        print("\nAnggota berhasil dihapus!")
    else:
        print("\nPenghapusan dibatalkan.")
    tombol_kembali()