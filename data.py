NOMINAL_KAS = 5000
JUMLAH_MINGGU = 4
MULAI_KAS = "01-06-2026"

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

data_transaksi = []

# menyimpan detail pembayaran kas per anggota:
# {"kode", "tanggal", "nim", "minggu", "nominal"}
data_pembayaran_kas = []


# fungsi buat nyari posisi index anggota berdasarkan nim
def cari_index_anggota(nim):
    for i in range(len(data_anggota)):
        if data_anggota[i]["nim"] == nim:
            return i

    return -1

# fungsi buat nyari posisi index transaksi berdasarkan kode transaksi
def cari_index_transaksi(kode):
    for i in range(len(data_transaksi)):
        if data_transaksi[i]["kode"] == kode:
            return i

    return -1

# fungsi buat bikin kode transaksi otomatis yang aman dari duplikat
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