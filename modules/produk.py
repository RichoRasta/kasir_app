
from utils.helper import save_json

def lihat_produk(produk):
    for nama, harga in produk.items():
        print(f"{nama} - Rp{harga:,}")

def tambah_produk(produk):
    nama = input("Nama: ")
    harga = int(input("Harga: "))
    produk[nama] = harga
    save_json("data/produk.json", produk)

def edit_produk(produk):
    nama = input("Produk: ")
    if nama in produk:
        produk[nama] = int(input("Harga baru: "))
        save_json("data/produk.json", produk)

def hapus_produk(produk):
    nama = input("Produk: ")
    produk.pop(nama, None)
    save_json("data/produk.json", produk)

def cari_produk(produk):
    key = input("Cari: ").lower()
    for nama, harga in produk.items():
        if key in nama.lower():
            print(nama, harga)
