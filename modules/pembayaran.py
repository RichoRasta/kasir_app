
def hitung_total(keranjang, produk):
    return sum(produk[n]*q for n,q in keranjang)

def bayar(keranjang, produk):
    total = hitung_total(keranjang, produk)
    member = input("Member? (y/n): ").lower() == "y"
    if member:
        total *= 0.9
    uang = int(input("Uang: "))
    print("Kembalian:", uang-total)

def cetak_struk(keranjang, produk):
    total = hitung_total(keranjang, produk)
    print("=== STRUK ===")
    for n,q in keranjang:
        print(f"{n} x{q}")
    print("Total:", total)
