class Menu:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

    def harga_diskon(self, persen):
        return self.harga - self.harga * persen / 100

es = Menu("Es Teh", 4000)
print(es.harga_diskon(10))

# Kesalahan: Pada fungsi def harga_diskon variabel nya kurang parameter self. Jadi, pas (es.harga_diskon(10) dipanggil, 2 argumen itu dikirim bersamaan padahal hanya ada 1 parameter
# Perbaikan: Menambahkan parameter self pada fungsi def harga_diskon. Jadi, object es ketampung di self dan angka 10 masuk ke persen