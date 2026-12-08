# Mengambil fungsi rupiah dari file menu.py
from menu import rupiah

# Menciptakan class bernama Pesanan
class Pesanan:

    # Menyimpan atribut class DISKON_MAHASISWA sebesar 10%
    DISKON_MAHASISWA = 0.1

    # Menciptakan method def __init__ dengan parameter (self, nomor, pembeli, mahasiswa)
    def __init__(self, nomor, pembeli, mahasiswa):

        # Menyimpan parameter nomor ke atribut self.nomor
        self.nomor = nomor

        # Menyimpan parameter pembeli ke atribut self.pembeli
        self.pembeli = pembeli

        # Menyimpan parameter mahasiswa ke atribut self.mahasiswa
        self.mahasiswa = mahasiswa

        # Menyimpan list kosong di atribut self.item untuk menampung belanjaan
        self.item = []

    # Menciptakan method untuk menambahkan menu yg dipesan ke daftar item
    def tambah(self, menu, jumlah):
        # Mengecek apakah stok menu tidak mencukupi untuk dikurangi
        if not menu.kurangi_stok(jumlah):
            # Jika stok tidak cukup langsung mengembalikan False
            return False
        # Menambahkan pasangan [menu, jumlah] ke dalam list self.item
        self.item.append([menu, jumlah])
        # Jika berhasil ditambahkan langsung mengembalikan True
        return True

    # Menciptakan method untuk menghitung total harga sebelum diskon
    def subtotal(self):
        # Menyimpan nilai awal 0 di variabel total
        total = 0
        # Melakukan perulangan untuk setiap menu dan jumlah di dalam self.item
        for menu, jumlah in self.item:
            # Menambahkan hasil kali harga menu dengan jumlah ke variabel total
            total += menu.harga * jumlah
        # Mengembalikan nilai total subtotal
        return total

    # Menciptakan method untuk menghitung potongan diskon mahasiswa
    def diskon(self):
        # Mengecek apakah pembeli berstatus mahasiswa (True)
        if self.mahasiswa:
            # Mengembalikan hasil subtotal dikali diskon 10% yg dibulatkan
            return round(self.subtotal() * self.DISKON_MAHASISWA)
        else:
            # Jika bukan mahasiswa mengembalikan nilai diskon 0
            return 0

    # Menciptakan method untuk menghitung total bayar akhir
    def total(self):
        # Mengembalikan nilai subtotal dikurangi diskon
        return self.subtotal() - self.diskon()

    # Menciptakan method untuk menyusun tampilan struk pesanan
    def struk(self):
        # Mengecek apakah pembeli berstatus mahasiswa untuk menentukan label teks
        if self.mahasiswa:
            # Menyimpan teks "Mahasiswa" ke variabel status
            status = "Mahasiswa"
        else:
            # Menyimpan teks "Umum" ke variabel status
            status = "Umum"

        # Membuat list baris berisi header nomor pesanan, nama pembeli, dan status
        baris = ["--- Pesanan #" + str(self.nomor) + " | " + self.pembeli + " (" + status + ") ---"]
        # Melakukan perulangan untuk setiap menu dan jumlah di dalam self.item
        for menu, jumlah in self.item:
            # Menambahkan baris rincian nama menu, jumlah, dan total harganya ke list baris
            baris.append("  " + menu.nama + " x" + str(jumlah) + " = " + rupiah(menu.harga * jumlah))

        # Menambahkan baris teks subtotal berformat rupiah ke list baris
        baris.append("Subtotal : " + rupiah(self.subtotal()))
        # Menambahkan baris teks diskon berformat rupiah ke list baris
        baris.append("Diskon   : " + rupiah(self.diskon()))
        # Menambahkan baris teks total bayar berformat rupiah ke list baris
        baris.append("Total    : " + rupiah(self.total()))
        # Menggabungkan semua isi list baris menjadi satu teks dengan pemisah enter (\n)
        return "\n".join(baris)

    # Menciptakan method bonus untuk membatalkan pesanan dan mengembalikan stok
    def batal(self):
        # Melakukan perulangan untuk setiap menu dan jumlah di dalam self.item
        for menu, jumlah in self.item:
            # Mengembalikan stok ke masing-masing menu menggunakan method tambah_stok
            menu.tambah_stok(jumlah)
        # Mengosongkan kembali list self.item setelah pesanan dibatalkan
        self.item = []

