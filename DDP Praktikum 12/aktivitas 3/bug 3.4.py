class Menu:
    def __init__(self, nama, stok):
        self.nama = nama
        self.stok = stok
        
    def habis(self):
        return self.stok == 0
        
jus = Menu("Jus Alpukat", 5)
if jus.habis():
    print("Maaf,", jus.nama, "habis")
else:
    print("Silakan,", jus.nama, "tersedia")
print(jus.habis())

# Kesalahan: Pada bagian if jus.habis pemanggilannya gak pake tanda kurung (). Jadi, if cuma ngecek object method nya aja bukan ngejalanin isinya
# Perbaikan: Menambahkan tanda kurung () sebagai wadah menjadi jus.habis(). Jadi, method nya beneran dijalanin buat ngecek stok