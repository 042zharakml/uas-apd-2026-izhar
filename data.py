NOMINAL_KAS = 20000
JUMLAH_MINGGU = 8

JENIS_TRANSAKSI = ("Kas", "Umum")
TIPE_TRANSAKSI = ("Pemasukan", "Pengeluaran")

data_anggota = [
    # {
    #     "nim": "2609101001",
    #     "nama": "Budi Santoso",
    # },
    # {
    #     "nim": "2609101002",
    #     "nama": "Siti Aminah",
    # },
    # {
    #     "nim": "2609101003",
    #     "nama": "Andi Pratama",
    # }
]

data_transaksi = [
    # {
    #     "kode": "TRX0001",
    #     "nim": "2609101001",
    #     "minggu": 1,
    #     "jenis": "Kas",
    #     "tipe": "Pemasukan",
    #     "nominal": 20000.0,
    #     "keterangan": "Bayar kas minggu 1"
    # },
    # {
    #     "kode": "TRX0002",
    #     "nim": "2609101002",
    #     "minggu": 1,
    #     "jenis": "Kas",
    #     "tipe": "Pemasukan",
    #     "nominal": 20000.0,
    #     "keterangan": "Bayar kas minggu 1"
    # },
    # {
    #     "kode": "TRX0003",
    #     "nim": "2609101001",
    #     "minggu": 2,
    #     "jenis": "Umum",
    #     "tipe": "Pengeluaran",
    #     "nominal": 10000.0,
    #     "keterangan": "Beli spidol dan penghapus"
    # }
]

# fungsi buat nyari posisi index anggota berdasarkan nim
def cari_index_anggota(nim):
    for i in range(len(data_anggota)):
        if data_anggota[i]["nim"] == nim:
            return i
        
    return -1

# fungsi buat nyari posisi index data transaksi berdasarkan kode
def cari_index_transaksi(kode):
    for i in range(len(data_transaksi)):
        if data_transaksi[i]["kode"] == kode:
            return i
        
    return -1

# fungsi buat bikin kode transaksi otomatis yang aman dari duplikat saat ada data dihapus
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