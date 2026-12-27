# Sistem Perpustakaan (Tugas OOP)

**Nama:** (isi nama)
**NIM:** (isi NIM)

## Deskripsi
Program berbasis terminal untuk mengelola koleksi perpustakaan (buku dan majalah), dibuat dengan Python.

## Fitur
- Melihat daftar koleksi
- Menambah buku atau majalah
- Meminjam koleksi
- Mengembalikan koleksi

## Penerapan Konsep OOP
| Konsep | Penerapan |
|---|---|
| Class dan Object | Class `Koleksi`, `Buku`, `Majalah`, `Perpustakaan`; object seperti buku "Laskar Pelangi" |
| Attribute dan Method | Atribut kode, judul, tahun; method `pinjam()`, `kembalikan()`, `info()` |
| Encapsulation | Atribut private (`__judul`, dll.), dibaca lewat `@property` |
| Inheritance | `Buku` dan `Majalah` mewarisi `Koleksi` |
| Polymorphism | `info()` menghasilkan tampilan berbeda untuk `Buku` dan `Majalah` |

## Cara Menjalankan
Butuh Python 3.6 atau lebih baru.

```bash
python main.py
```

## Catatan
Data hanya disimpan selama program berjalan.

## Screenshot
![Hasil program](screenshot.png)
