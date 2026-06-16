from modules.produk import lihat_produk, tambah_produk, edit_produk, hapus_produk, cari_produk
from modules.keranjang import tambah_ke_keranjang, lihat_keranjang, hapus_dari_keranjang
from modules.pembayaran import hitung_total, bayar, cetak_struk
from modules.laporan import tampilkan_laporan
from utils.helper import load_json

produk = load_json("data/produk.json")
keranjang = []

while True:
    print("\n=== KASIR MINI MARKET ===")
    print("1. Lihat Produk")
    print("2. Tambah Produk")
    print("3. Edit Produk")
    print("4. Hapus Produk")
    print("5. Cari Produk")
    print("6. Tambah ke Keranjang")
    print("7. Lihat Keranjang")
    print("8. Hapus dari Keranjang")
    print("9. Hitung Total")
    print("10. Bayar")
    print("11. Cetak Struk")
    print("12. Laporan")
    print("13. Keluar")

    p = input("Pilih: ")

    if p == "1": lihat_produk(produk)
    elif p == "2": tambah_produk(produk)
    elif p == "3": edit_produk(produk)
    elif p == "4": hapus_produk(produk)
    elif p == "5": cari_produk(produk)
    elif p == "6": tambah_ke_keranjang(produk, keranjang)
    elif p == "7": lihat_keranjang(keranjang, produk)
    elif p == "8": hapus_dari_keranjang(keranjang)
    elif p == "9": print("Total:", hitung_total(keranjang, produk))
    elif p == "10": bayar(keranjang, produk)
    elif p == "11": cetak_struk(keranjang, produk)
    elif p == "12": tampilkan_laporan()
    elif p == "13": break
