# Case 10 — Aksesibilitas transportasi umum ke faskes

Kode dan dokumentasi sumber data untuk artikel yang disiapkan ke *Scientific Journal of
Informatics* (SJI), Universitas Islam Syekh-Yusuf.

**Tim:** Kanahaya Nazwa Annisa, Nuraida Putri Sakinah, Muhammad Riziq Fawaz Muntaha, Mochammad Allgieansyah Jaeitha

**Pembimbing:** Mohammad Ridwan, Program Studi Sistem Informasi

## Repositori ini tidak memuat dataset

Yang disetor ke sini hanya kode, skrip atau petunjuk pengunduhan data, gambar dan tabel
hasil, serta dokumentasi sumber data di bawah. Yang **tidak** disetor: berkas dataset dalam
bentuk apa pun, salinan data mentah maupun hasil pembersihannya, data pribadi, serta
kredensial atau token.

Alasannya, data yang dipakai adalah milik pihak lain, dan mengunggahnya ulang sering
melanggar ketentuan penyedianya. Syarat reproduktibilitas jurnal tetap terpenuhi selama
pembaca bisa menempuh tiga hal: mengetahui dari mana data diperoleh, mengunduhnya sendiri,
lalu menjalankan kode yang sama. Tiga hal itulah yang didokumentasikan di bawah.

Berkas berekstensi data sudah diblokir lewat `.gitignore`. Kalau sebuah berkas data
terlanjur ter-*commit*, jangan hanya dihapus pada commit berikutnya, karena riwayat Git
masih menyimpannya. Laporkan ke pembimbing supaya riwayatnya dibersihkan.

## Sumber data

Case ini memakai **data sekunder**. Datanya tidak diunggah ke repositori ini. Lengkapi
tabel di bawah supaya pembaca artikel dapat mengunduhnya sendiri.

| Hal | Isi |
|---|---|
| Nama dataset | |
| Penyedia | |
| Tautan unduh | |
| Lisensi atau ketentuan pakai | |
| Boleh diunggah ulang? | *(cek halaman lisensinya, jangan dikira-kira)* |
| Tanggal diunduh | |
| Jumlah baris dan kolom | |
| Versi atau rilis | |

### Cara mengunduh

Tulis langkahnya di sini, atau sediakan `src/unduh_data.py` yang mengunduh otomatis.
Kalau pengunduhan memerlukan akun atau persetujuan ketentuan, tulis langkahnya apa adanya
— pembaca artikel perlu tahu bahwa langkah itu ada.

```
# contoh
python src/unduh_data.py --keluaran data/
```

## Cara menjalankan

```
pip install -r requirements.txt
python src/01_praproses.py
python src/02_latih.py
python src/03_evaluasi.py
```

Sesuaikan nama berkasnya dengan kode yang sebenarnya dibuat.

## Keluaran

Setiap angka yang masuk ke naskah harus bisa dihasilkan ulang oleh kode di `src/`.
Daftar di bawah menghubungkan tabel dan gambar artikel dengan skrip penghasilnya.

| Keluaran di artikel | Dihasilkan oleh | Berkas di `hasil/` |
|---|---|---|
| Tabel 1 | | |
| Tabel 2 | | |
| Gambar 2 | | |
| Gambar 3 | | |
| Gambar 4 | | |

## Catatan reproduktibilitas

| Hal | Isi |
|---|---|
| Versi Python | |
| Seed acak | |
| Perkiraan waktu jalan | |
| Kebutuhan memori | |

## Status

- [ ] Sumber data terdokumentasi
- [ ] Kode praproses
- [ ] Kode pemodelan
- [ ] Kode evaluasi
- [ ] Gambar hasil lengkap
- [ ] Seluruh angka naskah terisi dari keluaran kode
- [ ] Naskah lolos `tools/cek-placeholder.py`

## Memeriksa naskah sebelum setor

`tools/cek-placeholder.py` memeriksa berkas .docx dan melaporkan penanda yang masih
tersisa, jumlah gambar, serta referensi yang belum dirujuk:

```
pip install python-docx
python tools/cek-placeholder.py "Artikel-Case-10-*.docx"
```

## Case lain pada proyek yang sama

- Case 01: [Prevalensi stunting tingkat kabupaten](https://github.com/mridwan-sys/pbl-data-mining-case-01-stunting)
- Case 02: [Deteksi hoaks lintas bahasa daerah](https://github.com/mridwan-sys/pbl-data-mining-case-02-hoaks-bahasa-daerah)
- Case 03: [Prediksi gagal bayar kredit](https://github.com/mridwan-sys/pbl-data-mining-case-03-credit-scoring)
- Case 04: [Identifikasi dini dropout mahasiswa](https://github.com/mridwan-sys/pbl-data-mining-case-04-dropout)
- Case 06: [Prakiraan PM2.5 harian Jakarta](https://github.com/mridwan-sys/pbl-data-mining-case-06-pm25-jakarta)
- Case 07: [Prakiraan harga pangan hierarkis](https://github.com/mridwan-sys/pbl-data-mining-case-07-harga-pangan)
- Case 08: [Deteksi pencucian uang berbasis graf](https://github.com/mridwan-sys/pbl-data-mining-case-08-aml-graf)
- Case 09: [Prakiraan konsumsi energi bangunan](https://github.com/mridwan-sys/pbl-data-mining-case-09-energi-bangunan)

## Lisensi

Kode pada repositori ini memakai lisensi MIT, lihat [LICENSE](LICENSE). Lisensi itu berlaku
untuk kode saja, bukan untuk data pihak ketiga yang dirujuk di atas.
