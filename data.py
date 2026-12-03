import os
import json

NOMINAL_KAS = 5000
JUMLAH_MINGGU = 16
MULAI_KAS = "01-06-2026"

JENIS_TRANSAKSI = ("Kas", "Umum")
TIPE_TRANSAKSI = ("Pemasukan", "Pengeluaran")

def load_data_anggota():
    if not os.path.exists("data_anggota.json"):
        return []
    try:
        with open("data_anggota.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError: 
        return []

def simpan_data_anggota():
    with open("data_anggota.json", "w", encoding="utf-8") as file:
        json.dump(data_anggota, file, indent=4, ensure_ascii=False)
        
data_anggota = load_data_anggota()


def load_data_transaksi():
    if not os.path.exists("data_transaksi.json"):
        return []
    try:
        with open("data_transaksi.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError: 
        return []

def simpan_data_transaksi():
    with open("data_transaksi.json", "w", encoding="utf-8") as file:
        json.dump(data_transaksi, file, indent=4, ensure_ascii=False)

data_transaksi = load_data_transaksi()


def load_data_pembayaran_kas():
    if not os.path.exists("data_pembayaran_kas.json"):
        return []
    try:
        with open("data_pembayaran_kas.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError: 
        return []

def simpan_data_pembayaran_kas():
    with open("data_pembayaran_kas.json", "w", encoding="utf-8") as file:
        json.dump(data_pembayaran_kas, file, indent=4, ensure_ascii=False)

data_pembayaran_kas = load_data_pembayaran_kas()


def cari_index_anggota(nim):
    for i in range(len(data_anggota)):
        if data_anggota[i]["nim"] == nim:
            return i

    return -1

def cari_index_transaksi(kode):
    for i in range(len(data_transaksi)):
        if data_transaksi[i]["kode"] == kode:
            return i

    return -1

def buat_kode_transaksi():
    if len(data_transaksi) == 0:
        urutan = 1
    else:
        kode_terakhir = data_transaksi[-1]["kode"]
        urutan = int(kode_terakhir[3:]) + 1

    if urutan < 10:
        kode = f"TRX000{urutan}"
    elif urutan < 100:
        kode = f"TRX00{urutan}"
    elif urutan < 1000:
        kode = f"TRX0{urutan}"
    else:
        kode = f"TRX{urutan}"

    return kode