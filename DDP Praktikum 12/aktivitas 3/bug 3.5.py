class Pesanan:
    def __init__(self, pembeli):
        self.pembeli = pembeli
        self.item = []

    def tambah(self, nama, harga, jumlah):
        self.item.append([nama, harga, jumlah])

    def subtotal(self):
        total = 0
        for nama, harga, jumlah in self.item:
            total += harga * jumlah
        return total

p = Pesanan("Citra")
p.tambah("Nasi Goreng", 15000, 2)
p.tambah("Es Teh", 4000, 1)
bayar = p.subtotal() * 0.9
print("Bayar setelah diskon:", bayar)

# Kesalahan: Pada fungsi def subtotal cuma pake print("Subtotal:", total) tanpa return. Jadi, p.subtotal() ngembaliin nilai None dan pas dikali 0.9 langsung TypeError
# Perbaikan: Ganti print("Subtotal:", total) menjadi return total. Jadi, p.subtotal() ngembaliin angka 34000 dan bisa dikali 0.9