# Menciptakan fungsi untuk memformat angka menjadi teks rupiah dengan parameter angka
def rupiah(angka):
    # Mengembalikan nilai angka menjadi teks rupiah
    return "Rp" + format(angka, ",").replace(",", ".")

# Menciptakan class bernama menu
class Menu:

    # Menciptakan method  def __init__ dengan parameter (self, nama, harga, stok)
    def __init__(self, nama, harga, stok):

        # Menyimpan parameter nama ke atribut self.nama
        self.nama = nama

        # Menyimpan parameter harga ke atribut self.harga
        self.harga = harga

        # Menyimpan parameter stok ke atribut self._stok
        self._stok = stok

        # Menyimpan nilai awal 0 di atribut self.terjual
        self.terjual = 0

    # Menciptakan fungsi untuk melihat nilai _stok
    def sisa_stok(self):
    
        # Mengembalikan nilai _stok
        return self._stok

    # Menciptakan method untuk mengecek ketersediaan stok sesuai jumlah yg dipesan
    def tersedia(self, jumlah):
        # Mengembalikan True jika jumlah yg dipesan lebih dari 0 dan tidak melebihi ketersediaan stok pada _stok
        return 0 < jumlah <= self._stok

    # Menciptakan method untuk mengurangi stok yg ada saat ada item yang dibeli
    def kurangi_stok(self, jumlah):
        # Mengecek apakah stok tidak tersedia
        if not self.tersedia(jumlah):
            # Jika stok tidak tersedia langusung mengembalikan false
            return False
        # Mengurangi atribut self._stok sesuai jumlah yang dibeli
        self._stok -= jumlah
        # Menambah atribut self.terjual sebanyak jumlah yang dibeli
        self.terjual += jumlah
        # Jika tanda pengurangan stok berhasil langsung mengembalikan True
        return True

    # Menciptakan method untuk menambah stok
    def tambah_stok(self, jumlah):
        # Mengecek jika jumlah yang ditambah lebih dari 0
        if jumlah > 0:
            # Menambah atribut self._stok sesuai jumlah yg ditambah
            self._stok += jumlah
            # Mengurangi atribut self.terjual sebanyak jumlah yang dibatalkan, minimal 0
            self.terjual = max(0, self.terjual - jumlah)

    # Menciptakan method untuk mengubah objek self menjadi string saat di print
    def __str__(self):
        # Menggabungkan nama, harga berformat Rupiah, dan sisa stok menjadi satu teks
        return self.nama + " " + rupiah(self.harga) + " (stok " + str(self._stok) + ")"

# Mengecek apakah file ini dijalankan langsung
if __name__ == "__main__":
    
    # Membuat object Menu baru bernama m1 dengan nama "Es Teh", harga 4000, dan stok 5
    m1 = Menu("Es Teh", 4000, 5)
    
    # Menampilkan informasi awal m1 menggunakan method __str__
    print(m1)

    # Menguji pembelian 2 item, lalu menampilkan status berhasil, sisa stok, dan jumlah terjual
    print("Beli 2:", m1.kurangi_stok(2), "| Sisa:", m1.sisa_stok(), "| Terjual:", m1.terjual)

    # Menguji pembelian 10 item, lalu menampilkan status gagal dan sisa stok
    print("Beli 10:", m1.kurangi_stok(10), "| Sisa:", m1.sisa_stok())

    # Mengembalikan 1 stok menggunakan method tambah_stok
    m1.tambah_stok(1)

    # Menampilkan info terbaru m1 dan jumlah terjual setelah 1 item dibatalkan
    print("Setelah batal 1:", m1, "| Terjual:", m1.terjual)