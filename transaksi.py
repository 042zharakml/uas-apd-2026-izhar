from data import *
from tampilan import *

from prettytable import PrettyTable
from colorama import Fore, Style
from datetime import datetime


def hitung_saldo():
    total_pemasukan = 0
    total_pengeluaran = 0

    for trx in data_transaksi:
        if trx["tipe"] == "Pemasukan":
            total_pemasukan += trx["nominal"]
        elif trx["tipe"] == "Pengeluaran":
            total_pengeluaran += trx["nominal"]

    return total_pemasukan - total_pengeluaran


def tampilkan_total_kas():
    print(f"\nTotal kas keseluruhan: Rp{int(hitung_saldo())}")


def buat_tabel_transaksi(daftar):
    tabel = PrettyTable()
    tabel.field_names = [
        "Kode",
        "Tanggal",
        "Tipe",
        "Jenis",
        "Nominal",
        "Keterangan"
    ]

    for trx in daftar:
        tabel.add_row([
            trx["kode"],
            trx.get("tanggal", "-"),
            trx["tipe"],
            trx["jenis"],
            f"Rp{int(trx['nominal'])}",
            trx["keterangan"]
        ])

    tabel.align = "l"
    return tabel

def hitung_kas_terbayar(nim, minggu):
    total_kas = 0

    for p in data_pembayaran_kas:
        if p["nim"] == nim and p["minggu"] == minggu:
            total_kas += p["nominal"]

    return total_kas


def daftar_minggu_lunas(nim):
    lunas = set()

    for minggu in range(1, JUMLAH_MINGGU + 1):
        if hitung_kas_terbayar(nim, minggu) >= NOMINAL_KAS:
            lunas.add(minggu)

    return lunas


def riwayat_kas_anggota(nim):
    hasil = [p for p in data_pembayaran_kas if p["nim"] == nim]
    hasil.sort(key=lambda p: p["minggu"])
    return hasil


def buat_tabel_kas_anggota(nim):
    tabel = PrettyTable()
    tabel.field_names = ["Minggu", "Tanggal Bayar", "Nominal", "Kode Transaksi"]

    for p in riwayat_kas_anggota(nim):
        tabel.add_row([
            p["minggu"],
            p["tanggal"],
            f"Rp{int(p['nominal'])}",
            p["kode"]
        ])

    tabel.align = "l"
    return tabel


def simpan_transaksi(tanggal, jenis, tipe, nominal, keterangan):
    transaksi_baru = {
        "kode": buat_kode_transaksi(),
        "tanggal": tanggal,
        "jenis": jenis,
        "tipe": tipe,
        "nominal": nominal,
        "keterangan": keterangan.strip()
    }

    data_transaksi.append(transaksi_baru)
    return transaksi_baru["kode"]


def simpan_kas_harian(tanggal, jenis, nim, minggu, nominal):
    trx = None
    for t in data_transaksi:
        if (t["jenis"].lower() == "kas"
                and t["tipe"] == "Pemasukan"
                and t.get("tanggal") == tanggal):
            trx = t
            break

    if trx is None:
        trx = {
            "kode": buat_kode_transaksi(),
            "tanggal": tanggal,
            "jenis": jenis,
            "tipe": "Pemasukan",
            "nominal": 0,
            "keterangan": ""
        }
        data_transaksi.append(trx)

    trx["nominal"] += nominal

    data_pembayaran_kas.append({
        "kode": trx["kode"],
        "tanggal": tanggal,
        "nim": nim,
        "minggu": minggu,
        "nominal": nominal
    })

    jumlah = sum(1 for p in data_pembayaran_kas if p["kode"] == trx["kode"])
    trx["keterangan"] = f"Pembayaran kas ({jumlah} pembayaran)"

    return trx


def tambah_transaksi():
    while True:
        clear()

        tabel_jenis = PrettyTable()
        tabel_jenis.field_names = [Fore.YELLOW + "No", "Jenis Transaksi", "Keterangan" + Style.RESET_ALL]
        tabel_jenis.align = "l"

        tabel_jenis.add_row(["1", "Kas", f"Iuran kas wajib anggota (Rp{int(NOMINAL_KAS)}/minggu)"])
        tabel_jenis.add_row(["2", "Umum", "Pemasukan/pengeluaran operasional kas"])
        tabel_jenis.add_row(["3", "Kembali", "Kembali ke Menu Transaksi"])

        print("\n=== TAMBAH TRANSAKSI ===")
        print(tabel_jenis)

        jenis = pilih_menu(
            "Pilih jenis transaksi:",
            list(JENIS_TRANSAKSI),
            teks_kembali="Kembali ke Menu Transaksi"
        )

        if jenis is None:
            return

        if jenis.lower() == "kas":
            catat_jenis_kas(jenis)
            return
        elif jenis.lower() == "umum":
            catat_jenis_umum(jenis)
            return


def catat_jenis_kas(jenis):
    if len(data_anggota) == 0:
        clear()
        print("=== CATAT TRANSAKSI KAS ===")
        print("\nBelum ada anggota terdaftar!")
        tombol_kembali()
        return

    jumlah_ditambah = 0  # buat nyatet berapa pembayaran yang berhasil ditambah

    while True:
        clear()
        print("=== CATAT TRANSAKSI KAS ===")
        print("Ketik 0 pada input untuk kembali.\n")

        nim = None
        minggu = None

        tanggal = input_tanggal()

        # nim dan minggu cuma diminta kalau tanggal nggak dibatalin
        if tanggal is not None:
            while True:
                nim = input_nim("Masukkan NIM anggota: ")
                if nim is None:
                    break

                if cari_index_anggota(nim) == -1:
                    print("\nNIM tidak terdaftar!\n")
                    continue

                # tampilin tabel minggu, yang udah lunas nggak bisa dipilih
                minggu = input_minggu(JUMLAH_MINGGU, daftar_minggu_lunas(nim))
                break

        if tanggal is None or nim is None or minggu is None:
            keluar = konfirmasi("Yakin ingin keluar dari fitur ini?")
            if keluar is None or keluar:
                break
            continue

        # konfirmasi valid: tampilin ringkasan
        print("\n--- RINGKASAN TRANSAKSI ---")
        print("Tanggal  :", tanggal)
        print("NIM      :", nim)
        print("Minggu   :", minggu)
        print("Jenis    :", jenis)
        print("Tipe     : Pemasukan")
        print(f"Nominal  : Rp{int(NOMINAL_KAS)}\n")

        valid = konfirmasi("Apakah data sudah benar?")
        if valid is None or not valid:
            print("Data tidak jadi disimpan, silakan input ulang.")
            input("Tekan Enter untuk lanjut...")
            continue

        # simpan: digabung ke 1 riwayat per hari, detail nim/minggu disimpen terpisah
        trx = simpan_kas_harian(tanggal, jenis, nim, minggu, NOMINAL_KAS)
        jumlah_ditambah += 1

        print("\nPembayaran kas berhasil dicatat!")
        print("Kode transaksi:", trx["kode"])
        print(f"Total kas tanggal {tanggal}: Rp{int(trx['nominal'])}")
        tampilkan_total_kas()

        # konfirmasi tambah lagi / keluar
        while True:
            lagi = konfirmasi("Tambah transaksi kas lagi?")
            if lagi:
                break

            keluar = konfirmasi("Yakin ingin keluar dari fitur ini?")
            if keluar:
                lagi = False
                break

        if not lagi:
            break

    # catat berapa pembayaran yang ditambah, lalu balik ke menu transaksi
    print(f"\nJumlah pembayaran kas yang ditambahkan: {jumlah_ditambah}")
    print(f"Total pemasukan sesi ini: Rp{int(jumlah_ditambah * NOMINAL_KAS)}")
    tombol_kembali()


def catat_jenis_umum(jenis):
    clear()
    print("=== CATAT TRANSAKSI UMUM ===")
    print("Ketik 0 pada input untuk kembali.\n")

    tipe = pilih_menu(
        "Pilih tipe transaksi:",
        list(TIPE_TRANSAKSI),
        teks_kembali="Batal & Kembali ke Menu Transaksi"
    )
    if tipe is None:
        return

    tanggal = input_tanggal()
    if tanggal is None:
        return

    while True:
        print("\nKetik x untuk kembali.")
        nominal = input_nominal("Masukkan nominal: Rp")
        if nominal is None:
            return
        nominal = int(nominal)

        if tipe == "Pengeluaran" and nominal > hitung_saldo():
            print("Saldo kas tidak tersedia/mencukupi, silakan input ulang nominal!\n")
            continue

        break

    print("Ketik 0 pada input untuk kembali.\n")
    keterangan = input_teks("Masukkan keterangan: ")
    if keterangan is None:
        return

    kode = simpan_transaksi(tanggal, jenis, tipe, nominal, keterangan)

    print("\nTransaksi berhasil ditambahkan!")
    print("Kode transaksi:", kode)
    tampilkan_total_kas()

    tombol_kembali()


def lihat_transaksi():
    clear()
    print("=== RIWAYAT TRANSAKSI ===")

    if len(data_transaksi) == 0:
        print("Belum ada transaksi.")
        tombol_kembali()
        return

    print(buat_tabel_transaksi(data_transaksi))
    tampilkan_total_kas()

    pilihan = pilih_menu(
        "Pilih tindakan:",
        ["Urutkan Transaksi"],
        teks_kembali="Kembali ke Menu Transaksi"
    )

    if pilihan == "Urutkan Transaksi":
        urutkan_transaksi()


def edit_transaksi():
    clear()
    print("=== EDIT TRANSAKSI ===")

    if len(data_transaksi) == 0:
        print("Belum ada transaksi.")
        tombol_kembali()
        return

    while True:
        print("Ketik 0 pada input untuk kembali.\n")
        kode = input_teks("Masukkan kode transaksi: ")
        if kode is None:
            return

        kode = kode.upper()
        index = cari_index_transaksi(kode)

        if index == -1:
            print("Transaksi tidak ditemukan!")
        else:
            break

    trx = data_transaksi[index]

    print("\nDATA TRANSAKSI LAMA")
    print(buat_tabel_transaksi([trx]))

    if trx["jenis"].lower() == "kas":
        print("\nTransaksi kas adalah gabungan pembayaran per hari, tidak bisa diedit.")
        tombol_kembali()
        return

    print("\nKetik x untuk kembali (isi 0 jika transaksi dibatalkan).")
    nominal_baru = input_nominal("Masukkan nominal baru: Rp", boleh_nol=True)
    if nominal_baru is None:
        return
    nominal_baru = int(nominal_baru)

    print("Ketik 0 pada input untuk kembali.\n")
    keterangan_baru = input_teks("Masukkan keterangan baru: ")
    if keterangan_baru is None:
        return

    saldo_sekarang = hitung_saldo()

    if trx["tipe"] == "Pengeluaran":
        saldo_baru = saldo_sekarang + trx["nominal"] - nominal_baru
    else:
        saldo_baru = saldo_sekarang - trx["nominal"] + nominal_baru

    if saldo_baru < 0:
        print("Perubahan menyebabkan saldo negatif!")
        tombol_kembali()
        return

    trx["nominal"] = nominal_baru
    trx["keterangan"] = keterangan_baru.strip()

    print("\nTransaksi berhasil diperbarui!")
    tampilkan_total_kas()

    tombol_kembali()


def nilai_urut(trx, kunci):
    if kunci == "tanggal":
        try:
            return datetime.strptime(trx.get("tanggal", "-"), "%d-%m-%Y")
        except ValueError:
            return datetime.min
    return trx[kunci]


def urutkan_transaksi():
    while True:
        clear()
        print("=== SORTING TRANSAKSI ===")

        pilihan = pilih_menu(
            "Urutkan berdasarkan:",
            [
                "Nominal Terbesar",
                "Nominal Terkecil",
                "Tanggal Terlama",
                "Tanggal Terbaru"
            ],
            teks_kembali="Kembali ke Menu Transaksi"
        )

        if pilihan is None:
            return

        # salin list asli biar urutan data utama di data_transaksi nggak ikut berantakan
        hasil = data_transaksi.copy()

        # tentuin key dictionary dan arah urutan sesuai pilihan user
        if pilihan == "Nominal Terbesar":
            kunci = "nominal"
            besar_ke_kecil = True
        elif pilihan == "Nominal Terkecil":
            kunci = "nominal"
            besar_ke_kecil = False
        elif pilihan == "Tanggal Terlama":
            kunci = "tanggal"
            besar_ke_kecil = False
        elif pilihan == "Tanggal Terbaru":
            kunci = "tanggal"
            besar_ke_kecil = True

        # proses bubble sort: bandingin data bersebelahan lalu tukar posisinya kalau belum urut
        n = len(hasil)
        for i in range(n):
            for j in range(0, n - i - 1):
                nilai_kiri = nilai_urut(hasil[j], kunci)
                nilai_kanan = nilai_urut(hasil[j + 1], kunci)

                if besar_ke_kecil:
                    perlu_tukar = nilai_kiri < nilai_kanan
                else:
                    perlu_tukar = nilai_kiri > nilai_kanan

                if perlu_tukar:
                    sementara = hasil[j]
                    hasil[j] = hasil[j + 1]
                    hasil[j + 1] = sementara

        print("\nHASIL SORTING")
        print(buat_tabel_transaksi(hasil))
        tampilkan_total_kas()

        input("\nTekan Enter untuk kembali memilih urutan...")