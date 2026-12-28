# Cara menyetor

## Sekali di awal

1. Minta akses *collaborator* ke pembimbing.
2. Klon repositori:
   ```
   git clone <url-repositori>
   cd pbl-data-mining-case-10-akses-faskes
   ```

## Setiap kali menyetor

1. Bekerja di folder case masing-masing saja. Jangan menyunting folder tim lain.
2. Lengkapi `README.md` folder case: tabel sumber data, cara unduh, cara menjalankan.
3. Simpan kode di `src/`, gambar dan tabel hasil di `hasil/`.
4. Periksa tidak ada berkas data yang ikut:
   ```
   git status
   ```
   Kalau ada nama berkas berekstensi .csv, .xlsx, atau sejenisnya muncul di daftar,
   berhenti dan tanyakan ke pembimbing. Jangan dipaksa dengan `git add -f`.
5. Setor:
   ```
   git add .
   git commit -m "Case 10: <apa yang dikerjakan>"
   git push
   ```

## Yang sering keliru

| Keliru | Betul |
|---|---|
| Mengunggah dataset supaya "lengkap" | Cukup tulis sumbernya di README dan sediakan skrip unduhnya |
| Menaruh angka hasil hanya di naskah | Angka hasil juga keluar dari kode di `src/`, supaya bisa dihitung ulang |
| Nama berkas seperti `final_fix_revisi2.py` | Satu nama tetap, riwayatnya diurus Git |
| Jalur data ditulis mati, misalnya `D:/skripsi/data.csv` | Pakai jalur relatif dan satu variabel di awal skrip |
| Menyetor notebook berisi seluruh keluaran sel | Bersihkan keluaran dulu, atau simpan skrip .py-nya |

## Lupa menyertakan sumber data

README repositori ini **harus** memuat tautan sumber data. Artikel SJI mewajibkan bagian
Data Availability, dan bagian itu diisi dari README ini. Kalau sumbernya tidak dicatat
sejak awal, menelusurinya kembali setelah berbulan-bulan hampir selalu gagal.
