# Prediksi Curah Hujan Desember 2024, Kabupaten Malang

Prediksi curah hujan harian dengan pembelajaran mesin (Random Forest) dari data iklim harian Desember 2024, untuk lomba data mining Gelatik.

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

## Catatan

Draf dan percobaan lain disimpan di `_arsip/` dan tidak ikut ke repo.
