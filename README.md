# Prediksi Curah Hujan Desember 2024, Kabupaten Malang

Prediksi curah hujan harian dengan pembelajaran mesin (Random Forest) dari data iklim harian Desember 2024, untuk lomba data mining Gelatik.

## Hasil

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
