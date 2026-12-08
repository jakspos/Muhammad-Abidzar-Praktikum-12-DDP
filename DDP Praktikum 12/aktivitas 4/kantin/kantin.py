# Mengambil class Menu dan fungsi rupiah dari file menu.py
from menu import Menu, rupiah
# Mengambil class Pesanan dari file pesanan.py
from pesanan import Pesanan

# Menciptakan class bernama Kantin
class Kantin:

    # Menciptakan method def __init__ dengan parameter (self, nama)
    def __init__(self, nama):

        # Menyimpan parameter nama ke atribut self.nama
        self.nama = nama

        # Menyimpan list kosong di atribut self.daftar_menu untuk menampung menu
        self.daftar_menu = []

        # Menyimpan list kosong di atribut self.daftar_pesanan untuk menampung pesanan
        self.daftar_pesanan = []

    # Menciptakan method untuk menambahkan object menu ke daftar_menu
    def tambah_menu(self, menu):
        # Menambahkan object menu ke dalam list self.daftar_menu
        self.daftar_menu.append(menu)

    # Menciptakan method untuk mencari menu berdasarkan nama
    def cari_menu(self, nama):
        # Melakukan perulangan untuk setiap menu di dalam self.daftar_menu
        for menu in self.daftar_menu:
            # Mengecek apakah nama menu sama dengan nama yg dicari (huruf kecil semua)
            if menu.nama.lower() == nama.lower():
                # Jika ketemu langsung mengembalikan object menu tersebut
                return menu
        # Jika tidak ada yg cocok mengembalikan None
        return None

    # Menciptakan method untuk menampilkan semua daftar menu kantin
    def tampilkan_menu(self):
        # Menampilkan judul daftar menu dengan nama kantin
        print("=== Daftar Menu " + self.nama + " ===")
        # Melakukan perulangan untuk setiap menu di dalam self.daftar_menu
        for menu in self.daftar_menu:
            # Menampilkan info setiap menu menggunakan method __str__
            print("-", menu)

    # Menciptakan method untuk membuat object pesanan baru
    def buat_pesanan(self, pembeli, mahasiswa=False):
        # Menghitung nomor urut pesanan dari jumlah pesanan yg ada ditambah 1
        nomor = len(self.daftar_pesanan) + 1
        # Membuat object Pesanan baru dengan nomor, pembeli, dan status mahasiswa
        pesanan = Pesanan(nomor, pembeli, mahasiswa)
        # Menyimpan object pesanan baru ke dalam list self.daftar_pesanan
        self.daftar_pesanan.append(pesanan)
        # Mengembalikan object pesanan agar bisa langsung diisi item
        return pesanan

    # Menciptakan method untuk mencari pesanan berdasarkan nomor
    def cari_pesanan(self, nomor):
        # Melakukan perulangan untuk setiap pesanan di dalam self.daftar_pesanan
        for pesanan in self.daftar_pesanan:
            # Mengecek apakah nomor pesanan sama dengan nomor yg dicari
            if pesanan.nomor == nomor:
                # Jika ketemu langsung mengembalikan object pesanan tersebut
                return pesanan
        # Jika tidak ketemu mengembalikan None
        return None

    # Menciptakan method bonus untuk membatalkan pesanan berdasarkan nomor
    def batalkan_pesanan(self, nomor):
        # Mencari object pesanan sesuai nomor menggunakan method cari_pesanan
        pesanan = self.cari_pesanan(nomor)
        # Mengecek apakah pesanan tidak ditemukan
        if pesanan is None:
            # Jika tidak ditemukan langsung mengembalikan False
            return False
        # Memanggil method batal() pada pesanan untuk mengembalikan stok menu
        pesanan.batal()
        # Mengembalikan True tanda pembatalan pesanan berhasil
        return True

    # Menciptakan method untuk menghitung total pendapatan dari semua pesanan
    def pendapatan(self):
        # Menyimpan nilai awal 0 di variabel total
        total = 0
        # Melakukan perulangan untuk setiap pesanan di dalam self.daftar_pesanan
        for pesanan in self.daftar_pesanan:
            # Menambahkan total bayar tiap pesanan ke variabel total
            total += pesanan.total()
        # Mengembalikan nilai total pendapatan kantin
        return total

    # Menciptakan method untuk mencari menu yg paling banyak terjual
    def terlaris(self):
        # Menyimpan nilai awal None di variabel topseller
        topseller = None
        # Melakukan perulangan untuk setiap menu di dalam self.daftar_menu
        for menu in self.daftar_menu:
            # Mengecek apakah topseller masih None atau terjual menu ini lebih besar
            if topseller is None or menu.terjual > topseller.terjual:
                # Memperbarui variabel topseller dengan object menu ini
                topseller = menu
        # Mengembalikan object menu terlaris 
        return topseller

    # Menciptakan method untuk mendata nama menu yg stoknya habis
    def menu_habis(self):
        # Menyimpan list kosong di variabel habis
        habis = []
        # Melakukan perulangan untuk setiap menu di dalam self.daftar_menu
        for menu in self.daftar_menu:
            # Mengecek apakah sisa stok menu sama dengan 0
            if menu.sisa_stok() == 0:
                # Menambahkan nama menu ke dalam list habis
                habis.append(menu.nama)
        # Mengembalikan list berisi nama menu yg habis
        return habis

    # Menciptakan method untuk menampilkan laporan penjualan kantin
    def laporan(self):
        # Menampilkan header laporan dengan nama kantin
        print("Laporan Penjualan " + self.nama )
        # Menampilkan jumlah transaksi pesanan yg masuk
        print("Total Transaksi:", len(self.daftar_pesanan))
        # Menampilkan total pendapatan kantin dalam format rupiah
        print("Total Pendapatan:", rupiah(self.pendapatan()))
        # Mencari menu terlaris menggunakan method terlaris
        terlaris = self.terlaris()
        # Mengecek apakah ada menu yg terjual (terlaris bukan None)
        if terlaris is not None:
            # Menampilkan nama menu terlaris beserta jumlah terjualnya
            print("Menu Terlaris: ", terlaris.nama, "(" + str(terlaris.terjual) + " terjual)")
        else:
            # Jika belum ada yg terjual menampilkan tanda strip
            print("Menu Terlaris: -")