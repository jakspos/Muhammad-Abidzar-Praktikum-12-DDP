"""Kantin Digital - program utama Praktikum 12."""
# Mengambil modul bawaan random untuk mengacak angka dan pilihan
import random
# Mengambil class Menu dan fungsi rupiah dari file menu.py
from menu import Menu, rupiah
# Mengambil class Kantin dari file kantin.py
from kantin import Kantin

# Menyimpan teks NIM ke variabel NIM
NIM = "0110226126"
# Menyimpan teks nama panggilan ke variabel NAMA_PANGGILAN
NAMA_PANGGILAN = "Bijar"

# Mengambil digit terakhir NIM sebagai angka, jika "0" diganti jadi 10
A = int(NIM[-1]) if NIM[-1] != "0" else 10
# Mengambil 2 digit terakhir NIM sebagai angka, jika kurang dari 10 ditambah 10
B = int(NIM[-2:]) if int(NIM[-2:]) >= 10 else int(NIM[-2:]) + 10
# Mengubah NIM menjadi angka bulat dan menyimpannya ke variabel SEED
SEED = int(NIM)

# Menyimpan daftar tuple berisi nama menu dan harga ke variabel DATA_MENU
DATA_MENU = [("Nasi Goreng", 15000), ("Mie Ayam", 13000), ("Soto Betawi", 18000),
            ("Gado-gado", 12000), ("Es Teh", 4000), ("Jus Alpukat", 10000)]
# Menyimpan daftar tuple berisi nama pembeli dan status mahasiswa ke variabel PEMBELI
PEMBELI = [("Aisyah", True), ("Pak Rahmat", False), ("Bima", True),
            ("Bu Sari", False), ("Citra", True)]


# Menciptakan fungsi siapkan dengan parameter (seed)
def siapkan(seed):
    """Membuat kantin dan mengisi menu dengan stok acak 3-8."""
    # Mengatur titik awal pengacakan angka agar hasilnya konsisten sesuai seed
    random.seed(seed)
    # Membuat object Kantin baru bernama "Dapur NF" ke variabel kantin
    kantin = Kantin("Dapur NF")
    # Melakukan perulangan untuk setiap nama dan harga di dalam DATA_MENU
    for nama, harga in DATA_MENU:
        # Menambahkan object Menu baru dengan stok acak antara 3 sampai 8 ke kantin
        kantin.tambah_menu(Menu(nama, harga, random.randint(3, 8)))
    # Mengembalikan object kantin yang sudah terisi menu
    return kantin


# Menciptakan fungsi simulasi dengan parameter (kantin)
def simulasi(kantin):
    """Lima pembeli memesan 1-3 item acak, masing-masing 1-3 porsi."""
    # Menyimpan nilai awal 0 di variabel ditolak untuk menghitung pesanan yg gagal
    ditolak = 0
    # Melakukan perulangan untuk setiap pembeli dan status mahasiswa di dalam PEMBELI
    for pembeli, mahasiswa in PEMBELI:
        # Membuat pesanan baru di kantin dan menyimpannya ke variabel p
        p = kantin.buat_pesanan(pembeli, mahasiswa)
        # Melakukan perulangan acak sebanyak 1 sampai 3 kali untuk memilih item menu
        for _ in range(random.randint(1, 3)):
            # Memilih satu object menu secara acak dari kantin.daftar_menu
            menu = random.choice(kantin.daftar_menu)
            # Menentukan jumlah porsi secara acak antara 1 sampai 3
            jumlah = random.randint(1, 3)
            # Mengecek apakah item gagal ditambahkan ke pesanan karena stok kurang
            if not p.tambah(menu, jumlah):
                # Menambah hitungan variabel ditolak sebanyak 1
                ditolak += 1
    # Mengembalikan jumlah item yg ditolak
    return ditolak


# Menciptakan fungsi utama bernama main
def main():
    # Menyiapkan object kantin beserta daftar menunya menggunakan fungsi siapkan
    kantin = siapkan(SEED)
    # Menampilkan judul daftar menu pagi ini
    print("=== MENU PAGI INI ===")
    # Melakukan perulangan untuk setiap menu di dalam kantin.daftar_menu
    for menu in kantin.daftar_menu:
        # Menampilkan informasi tiap menu menggunakan method __str__
        print(menu)

    # Menjalankan simulasi pembeli acak dan menyimpan jumlah item ditolak
    ditolak = simulasi(kantin)

    # Pesanan Anda sendiri
    # Membuat object pesanan baru atas nama NAMA_PANGGILAN dengan status mahasiswa True
    saya = kantin.buat_pesanan(NAMA_PANGGILAN, True)
    # Melakukan perulangan untuk memesan 3 menu tertentu dengan jumlah sesuai rumus NIM
    for nama, jumlah in [("Nasi Goreng", A % 3 + 1), ("Es Teh", 2), ("Jus Alpukat", B % 4 + 1)]:
        # Mencari object menu berdasarkan nama menggunakan method cari_menu
        menu = kantin.cari_menu(nama)
        # Mengecek apakah menu gagal ditambahkan ke pesanan saya karena stok kurang
        if not saya.tambah(menu, jumlah):
            # Menampilkan pesan maaf beserta sisa stok menu yg tersedia
            print("Maaf,", nama, "tinggal", menu.sisa_stok(), "porsi")
            # Menambah hitungan variabel ditolak sebanyak 1
            ditolak += 1

    # Menampilkan judul bagian struk transaksi
    print("\n=== STRUK ===")
    # Melakukan perulangan untuk setiap pesanan p di dalam kantin.daftar_pesanan
    for p in kantin.daftar_pesanan:
        # Menampilkan rincian struk tiap pesanan menggunakan method struk()
        print(p.struk())

    # Menampilkan judul bagian laporan penjualan kantin
    print("\n=== LAPORAN", kantin.nama, "===")

    # Menampilkan total jumlah transaksi pesanan yg masuk
    print("Jumlah pesanan :", len(kantin.daftar_pesanan))

    # Menampilkan total item pesanan yg ditolak karena stok habis/kurang
    print("Item ditolak   :", ditolak)

    # Menampilkan total pendapatan kantin dalam format rupiah
    print("Pendapatan     :", rupiah(kantin.pendapatan()))

    # Mencari menu paling laris dan menyimpannya ke variabel terlaris
    terlaris = kantin.terlaris()

    # Menampilkan nama menu terlaris beserta jumlah porsi yg terjual
    print("Terlaris       :", terlaris.nama, "-", terlaris.terjual, "porsi")

    # Menampilkan daftar nama menu yg stoknya sudah habis (0)
    print("Menu habis     :", kantin.menu_habis())

    # Menampilkan judul bagian sisa stok akhir
    print("\n=== SISA STOK ===")
    
    # Melakukan perulangan untuk setiap menu di dalam kantin.daftar_menu
    for menu in kantin.daftar_menu:
        # Menampilkan informasi sisa stok tiap menu
        print(menu)


# Mengecek apakah file ini dijalankan langsung (bukan di-import file lain)
if __name__ == "__main__":
    # Memanggil fungsi main untuk menjalankan seluruh program
    main()