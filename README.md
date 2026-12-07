
# Mini Roulette Game

## Pendahuluan

Mini Roulette Game merupakan permainan sederhana berbasis Python yang menggunakan sistem pengacakan angka. Pemain diminta menebak warna yang akan muncul dari hasil putaran roulette. Program ini dibuat untuk menerapkan penggunaan fungsi, percabangan, perulangan, modul, serta pengelolaan data dalam Python.

## Fitur Utama

- Menebak warna merah, hitam, atau hijau.
- Menghasilkan angka roulette secara acak dari 0 sampai 36.
- Mendapatkan poin jika tebakan benar.
- Menampilkan total skor pemain.
- Menampilkan riwayat permainan.
- Menampilkan aturan permainan.

## Panduan Instalasi

1. Pastikan Python sudah terpasang pada komputer.
2. Unduh repository ini melalui GitHub.
3. Ekstrak file ZIP yang telah diunduh.
4. Buka folder proyek menggunakan terminal atau Visual Studio Code.

## Panduan Menjalankan Program

Jalankan perintah berikut pada terminal di dalam folder proyek:

```bash
python main.py
```

Setelah program berjalan, menu utama akan ditampilkan. Pemain dapat memilih menu permainan, melihat skor, melihat riwayat, membaca aturan, atau keluar dari program.

## Dokumentasi Teknis

### Struktur File

| File | Keterangan |
|---|---|
| `main.py` | Program utama dan menu permainan |
| `roulette.py` | Pengacakan angka dan penentuan warna |
| `scoreboard.py` | Pengelolaan skor dan riwayat permainan |
| `test_roulette.py` | Pengujian fungsi roulette |
| `test_scoreboard.py` | Pengujian fungsi scoreboard |

### Alur Kerja Program

Program dimulai dengan menampilkan menu utama. Pemain memilih menu yang tersedia. Jika memilih permainan, pemain memasukkan tebakan warna. Program kemudian menghasilkan angka secara acak dan menentukan warna hasilnya. Tebakan pemain dibandingkan dengan hasil tersebut untuk menentukan poin. Skor dan riwayat permainan dapat dilihat melalui menu yang tersedia.

### Pengujian Program

Pengujian dilakukan menggunakan dua file berikut:

- `python test_roulette.py`
- `python test_scoreboard.py`

Kedua file digunakan untuk menguji fungsi pengacakan, validasi angka, penentuan warna, serta pengelolaan skor dan riwayat.

## Kontributor

| Nama | NIM | GitHub |
|---|---|---|
| Samuel Ariel Pangaila | 260211060064 | [@SAMSS17](https://github.com/SAMSS17) |
| Muhammad Fachrel Mokoginta | 260211060114 | [@farelmokoginta98-svg](https://github.com/farelmokoginta98-svg) |
| Reyhan Mufli Gusti Wawan | 260211060014 | [@reyhanwawan9-arch](https://github.com/reyhanwawan9-arch) |
