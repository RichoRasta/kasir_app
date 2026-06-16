
import json

def tampilkan_laporan():
    try:
        with open("data/transaksi.json","r",encoding="utf-8") as f:
            data=json.load(f)
        print("Jumlah transaksi:", len(data))
    except:
        print("Belum ada transaksi")
