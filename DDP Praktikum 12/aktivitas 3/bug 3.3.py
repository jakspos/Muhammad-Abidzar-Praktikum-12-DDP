class Menu:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def __str__(self):
        return self.nama + " stok " + str(self.stok)
    
mie = Menu("Mie Ayam", 13000, 5)
print(mie.nama)
print(mie)

# Kesalahan: Pada fungsi def __init__, di baris stok = stok. Jadi nilai stok hanya menempel sementara dan langsung hilang setelah def __init__ selesai
# Perbaikan: Menambahkan awalan atribut objek pada baris stok = stok menjadi self.stok = stok. Jadi nilai stok menempel permanen pada self.stok