"""Sistem Perpustakaan sederhana dengan konsep OOP."""


class Koleksi:
    """Class induk untuk semua koleksi perpustakaan."""

    def __init__(self, kode, judul, tahun):
        # Encapsulation: atribut private
        self.__kode = kode
        self.__judul = judul
        self.__tahun = tahun
        self.__tersedia = True

    @property
    def kode(self):
        return self.__kode

    @property
    def judul(self):
        return self.__judul

    @property
    def tahun(self):
        return self.__tahun

    @property
    def tersedia(self):
        return self.__tersedia

    def pinjam(self):
        if not self.__tersedia:
            return False
        self.__tersedia = False
        return True

    def kembalikan(self):
        if self.__tersedia:
            return False
        self.__tersedia = True
        return True

    def info(self):
        status = "Tersedia" if self.__tersedia else "Dipinjam"
        return f"[{self.kode}] {self.judul} ({self.tahun}) - {status}"


class Buku(Koleksi):
    """Inheritance: Buku mewarisi Koleksi."""

    def __init__(self, kode, judul, tahun, penulis):
        super().__init__(kode, judul, tahun)
        self.__penulis = penulis

    # Polymorphism: method info() diubah sesuai jenis koleksi
    def info(self):
        return f"Buku    : {super().info()} | Penulis: {self.__penulis}"


class Majalah(Koleksi):
    """Inheritance: Majalah mewarisi Koleksi."""

    def __init__(self, kode, judul, tahun, edisi):
        super().__init__(kode, judul, tahun)
        self.__edisi = edisi

    def info(self):
        return f"Majalah : {super().info()} | Edisi: {self.__edisi}"


class Perpustakaan:
    def __init__(self):
        self.__daftar = {}

    def tambah(self, koleksi):
        if koleksi.kode in self.__daftar:
            return False
        self.__daftar[koleksi.kode] = koleksi
        return True

    def cari(self, kode):
        return self.__daftar.get(kode)

    def tampilkan(self):
        print("\n=== DAFTAR KOLEKSI ===")
        for koleksi in self.__daftar.values():
            print(koleksi.info())


def input_wajib(pesan):
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        print("Input tidak boleh kosong.")


def input_tahun():
    while True:
        nilai = input_wajib("Tahun terbit : ")
        if nilai.isdecimal():
            return int(nilai)
        print("Tahun harus berupa angka.")


def tambah_koleksi(perpus):
    jenis = input_wajib("Jenis (1=Buku, 2=Majalah): ")
    if jenis not in ("1", "2"):
        print("Jenis tidak valid.")
        return

    kode = input_wajib("Kode         : ").upper()
    if perpus.cari(kode):
        print("Kode sudah digunakan.")
        return

    judul = input_wajib("Judul        : ")
    tahun = input_tahun()

    if jenis == "1":
        koleksi = Buku(kode, judul, tahun, input_wajib("Penulis      : "))
    else:
        koleksi = Majalah(kode, judul, tahun, input_wajib("Edisi        : "))

    perpus.tambah(koleksi)
    print("Koleksi berhasil ditambahkan.")


def ubah_status(perpus, pinjam):
    koleksi = perpus.cari(input_wajib("Masukkan kode: ").upper())
    if koleksi is None:
        print("Koleksi tidak ditemukan.")
    elif pinjam:
        print("Berhasil dipinjam." if koleksi.pinjam() else "Sedang dipinjam.")
    else:
        print("Berhasil dikembalikan." if koleksi.kembalikan()
              else "Koleksi ini belum dipinjam.")


def main():
    perpus = Perpustakaan()
    # Object: data awal
    perpus.tambah(Buku("B001", "Laskar Pelangi", 2005, "Andrea Hirata"))
    perpus.tambah(Buku("B002", "Bumi Manusia", 1980, "Pramoedya A. Toer"))
    perpus.tambah(Majalah("M001", "National Geographic", 2024, "Maret"))

    while True:
        print("\n=== SISTEM PERPUSTAKAAN ===")
        print("1. Lihat koleksi")
        print("2. Tambah koleksi")
        print("3. Pinjam koleksi")
        print("4. Kembalikan koleksi")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            perpus.tampilkan()
        elif pilihan == "2":
            tambah_koleksi(perpus)
        elif pilihan == "3":
            ubah_status(perpus, pinjam=True)
        elif pilihan == "4":
            ubah_status(perpus, pinjam=False)
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Menu tidak tersedia.")


if __name__ == "__main__":
    main()
