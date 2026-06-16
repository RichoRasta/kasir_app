
def tambah_ke_keranjang(produk, keranjang):
    nama = input("Produk: ")
    if nama in produk:
        qty = int(input("Qty: "))
        keranjang.append((nama, qty))

def lihat_keranjang(keranjang, produk):
    for nama, qty in keranjang:
        print(f"{nama} x{qty} = Rp{produk[nama]*qty:,}")

def hapus_dari_keranjang(keranjang):
    nama = input("Produk: ")
    keranjang[:] = [x for x in keranjang if x[0] != nama]
