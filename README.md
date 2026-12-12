# Prediksi Curah Hujan Desember 2024, Kabupaten Malang

## Bisakah cuaca kemarin memprediksi hujan?

Pada tujuh hari terakhir Desember 2024, galat absolut rata-rata median historis sebesar 10,89 mm. Random Forest menghasilkan 15,02 mm. Keduanya meleset pada hujan terlebat.

![25–31 Des 2024 · mm](insights/figure.svg)

[Studi interaktif](https://kiel0712.github.io/hujan.html?lang=id) · [Tabel hasil](insights/results.csv) · [Kode Python](insights/report.py)

Pada setiap tanggal uji, saya melatih ulang 300 pohon dengan data terdahulu, memakai suhu maksimum dan kecepatan angin sehari sebelumnya. Empat pengukuran hujan yang tidak tersedia tetap kosong. Pergeseran waktu dilakukan sebelum penyaringan.

Hanya tersedia 19–25 pasangan latih. Notebook awal memakai pembagian acak dan fitur hari yang sama. Skor terstandardisasinya tidak dapat dibandingkan langsung dengan ramalan satu hari ini.

Jalankan `python insights/report.py` dari akar repositori untuk menghitung ulang tabel hasil. Gunakan numpy, pandas, openpyxl dan scikit-learn.

<!-- detail -->
### Apakah satu hari hujan menentukan hasil?

Tanpa hujan 53 mm pada 26 Desember, MAE median sebesar 5,28 mm dan Random Forest 10,05 mm. Selisih paling kecil terjadi ketika 25 Desember dikeluarkan.

![Selisih MAE per hari yang dilepas](insights/detail.svg)

Saya mengeluarkan satu tanggal secara bergantian dari penilaian tanpa melatih ulang model. Setiap titik membandingkan enam hari. Selisih positif berarti galat median lebih kecil. Tujuh kelompok yang tumpang tindih ini belum mewakili bulan lain.

[Data grafik](insights/detail.csv) · [Skrip Python](insights/detail.py) · [Buka visualisasi](https://kiel0712.github.io/hujan.html?lang=id#detail-study)

Jalankan `python insights/detail.py` dari akar repositori untuk menghasilkan kembali tabel ini dari data yang disertakan.

<!-- /detail -->

## Arsip eksperimen lomba dengan pembagian acak

Skor berikut memakai fitur hari yang sama serta standardisasi pada seluruh deret. Gunakan uji berurutan di atas untuk membahas kemampuan meramal.

Prediksi curah hujan harian dengan pembelajaran mesin (Random Forest) dari data iklim harian Desember 2024, untuk lomba data mining Gelatik.

### Hasil eksperimen awal

| Model | Fitur | R² data uji | MAE (skala terstandardisasi) |
|---|---|---|---|
| Regresi linear | TX (suhu maksimum), FF_AVG (kecepatan angin rata-rata) | 0,19 | 0,45 |
| Random Forest + grid search (CV 5 lipatan di data latih) | TX, FF_AVG | 0,70 | 0,20 |

![Prediksi vs aktual, Random Forest](docs/prediksi_vs_aktual.png)

## Keterbatasan

Proyek ini dibuat untuk lomba dengan data yang sangat terbatas. Angka di atas sebaiknya dibaca sebagai latihan alur kerja, bukan bukti bahwa model bisa meramal curah hujan:

- Datanya hanya 31 hari (Desember 2024), dan data ujinya 7 hari. Dengan 7 titik, R² bisa berubah besar hanya karena satu hari.
- Data dibagi secara acak, padahal ini deret waktu. Hari yang berdekatan bisa masuk ke data latih dan data uji sekaligus, sehingga skor uji terlalu optimistis. Pembagian berdasarkan waktu (latih di awal bulan, uji di akhir bulan) lebih jujur.
- Kode 8888 dari BMKG ("tidak terukur") dan nilai kosong diganti 0, sehingga hari yang tidak terukur tercatat sebagai hari tanpa hujan.
- Standardisasi dihitung dari seluruh data sebelum dibagi, sehingga informasi data uji ikut masuk ke tahap latih.

## Isi

| Folder | Isi |
|---|---|
| `notebooks/prediksi_curah_hujan.ipynb` | Pipeline lengkap: impor data, pra-pemrosesan, model, evaluasi |
| `data/` | Laporan iklim harian (`.xlsx`; kolom TN, TX, TAVG, RH_AVG, RR, SS, FF_X, DDD_X, FF_AVG, DDD_CAR) |
| `output/` | Visualisasi pohon Random Forest (`random_forest_tree`, `.pdf`) |
| `laporan/` | Laporan lomba (`.docx`) |

## Menjalankan

```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```
Notebook membaca data lewat `../data/`, jadi jalankan dari folder `notebooks/`.
