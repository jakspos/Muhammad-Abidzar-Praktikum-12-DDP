class Menu:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

soto = Menu("Soto Betawi", 18000)
print(soto.nama)

# Kesalahan: Pada bagian fungsi def _init_ garis bawahnya kurang satu, Jadi, pas Menu("Soto Betawi", 18000) dipanggil, python gak ngenalin itu sebagai constructor dan dianggap gak nerima argumen
# Perbaikan: Menambahkan garis bawah pada fungsi def _init menjadi def __init__. Jadi, python ngenalin sebagai constructor dan data argumennya bisa masuk