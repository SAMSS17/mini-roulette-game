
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


```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan Menu Utama]
    B --> C[/Masukkan Pilihan Menu/]
    C --> D{Pilihan Menu}

    D -->|1| E[/Masukkan Tebakan Warna/]
    E --> F{Tebakan Valid?}
    F -->|Tidak| G[Tampilkan Pesan Pilihan Tidak Tersedia]
    G --> B

    F -->|Ya| H[Acak Angka Roulette 0-36]
    H --> I[Tentukan Warna Hasil]
    I --> J{Tebakan Benar?}
    J -->|Ya| K[Tampilkan Pesan Benar dan 10 Poin]
    J -->|Tidak| L[Tampilkan Pesan Tebakan Belum Tepat]
    K --> M[Simpan Hasil Permainan]
    L --> M
    M --> B

    D -->|2| N[Tampilkan Total Skor]
    N --> B
    D -->|3| O[Tampilkan Riwayat Permainan]
    O --> B
    D -->|4| P[Tampilkan Aturan Permainan]
    P --> B
    D -->|5| Q[Tampilkan Pesan Permainan Selesai]
    Q --> R([Selesai])
    D -->|Selain 1-5| S[Tampilkan Pesan Menu Tidak Valid]
    S --> B
```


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
