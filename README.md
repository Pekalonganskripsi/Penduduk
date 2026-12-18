# Penduduk — Data dan Analisis

Repositori data dan analisis untuk artikel *Evaluating Hyperparameter Optimization Across Three Forecasting Pipelines for Short Time Series*: peramalan kemiskinan provinsi di Indonesia, 2015–2025, untuk tiga keluarga model (BiLSTM, PatchTST, TabPFN) dan tiga mekanisme penyetelan hyperparameter (TPE, Random, GWO–Lévy).

## Ringkasan

- **Panel**: 34 provinsi × 11 tahun (374 baris). Provinsi pemekaran Papua digabung kembali ke provinsi induk dengan bobot jumlah penduduk agar batas wilayah konsisten sepanjang 2015–2025.
- **Notebook analisis** (`hasilpenelitianv3_analisis_data.ipynb`, 32 sel) memuat seluruh tahap analisis data: perhitungan ulang statistik dari berkas mentah, tabel naskah berformat koma desimal, inferensi lintas lima ulangan, gambar, dan 52 pemeriksaan konsistensi yang seluruhnya lulus.
- Notebook hanya **membaca** berkas: tidak menulis berkas, tidak melatih model, dan tidak menjalankan pencarian hyperparameter. Seluruh keluaran sudah tertanam (executed).

## Isi repositori

| Path | Isi |
| --- | --- |
| `hasilpenelitianv3_analisis_data.ipynb` | Notebook analisis data final beserta keluarannya (52/52 pemeriksaan lulus) |
| `analisis_tambahan2.py` | Modul statistik murni numpy/pandas/scipy: `komposit_papua`, `mase_per_origin`, Friedman, Holm, bootstrap silang, TOST, pembandingan mekanisme; disisipkan di notebook |
| `hasil_analisis_komposit_papua.csv` | Panel komposit 34 provinsi × 11 tahun (374 baris) |
| `outputs/panel_miskin_long.csv` | Panel panjang hasil ingest XLSX BPS (578 baris; `sem == 0` → 374 baris panel 34 provinsi) |
| `outputs_tahap2/` | Keluaran eksperimen tersimpan: 145 CSV, 5 PNG, 5 MD |
| `Jumlah dan Persentase Penduduk Miskin Menurut Provinsi/` | 11 berkas XLSX BPS, 2015–2025 (sumber data mentah) |
| `gambar/` | 5 PNG gambar naskah |

### Rincian `outputs_tahap2/`

- Akar: `prediksi_tahap2.csv` (3.264 prakiraan = 16 konfigurasi × 34 provinsi × 6 origin), `prediksi_per_seed_tahap2.csv`, `hyperparams_tahap2.csv`, `biaya_tahap2.csv`, `mae_per_provinsi_tahap2.csv`, `metrik_konfig_tahap2.csv`, `default_validasi.csv`, `waktu_eval_tahap2.csv`, `ablas_bilstm_tpe.csv`, `seleksi_top5_*.csv`.
- `log_kandidat/`: 9 berkas × 50 kandidat (3 keluarga × 3 mekanisme).
- `tahap3/`, `tahap4/`, `tahap5/`: keluaran analisis pendukung (manfaat penyetelan, lawan naïve, MAE per origin, TOST, konsistensi antarmekanisme, biaya penyetelan, validasi, efek model tunggal, kurva konvergensi).
- `naskah_v3/`, `naskah_v4/`: tabel dan gambar naskah (Tabel 1, 3–9; Friedman lima ulangan, efek rata-rata lima ulangan, kontras arsitektur).
- `u1/`–`u4/`: keluaran empat ulangan penyetelan tambahan.

## Sumber data

Data mentah berasal dari Badan Pusat Statistik (BPS), tabel *Jumlah dan Persentase Penduduk Miskin Menurut Provinsi*, 2015–2025:
<https://www.bps.go.id/id/statistics-table/3/UkVkWGJVZFNWakl6VWxKVFQwWjVWeTlSZDNabVFUMDkjMw==/jumlah-dan-persentase-penduduk-miskin-menurut-provinsi--2024.html>

## Cara menjalankan

Kebutuhan: Python 3.10, `numpy`, `pandas`, `scipy`, `matplotlib`, `IPython`/Jupyter. Notebook dikembangkan dengan numpy 1.24.3, pandas 2.2.2, scipy 1.15.3, matplotlib 3.9.2.

**Lokal** (dari folder proyek):

```bash
jupyter nbconvert --to notebook --execute --inplace hasilpenelitianv3_analisis_data.ipynb
```

atau buka di Jupyter lalu jalankan semua sel. Notebook mencari folder proyek dari direktori kerja atau folder induknya, jadi cukup diletakkan di folder yang sama dengan `outputs_tahap2/`, `hasil_analisis_komposit_papua.csv`, dan `outputs/panel_miskin_long.csv`.

**Kaggle**: unggah folder proyek sebagai dataset, lampirkan ke notebook, lalu *Run All*. Folder proyek dideteksi otomatis (termasuk di `/kaggle/input`). Bila ingin keluaran lebih kecil, ubah `TAMPILKAN_GAMBAR = False` di sel penyiapan.

Catatan:

- Perhitungan ulang panel komposit langsung dari 11 XLSX BPS hanya berjalan bila folder XLSX tersedia; bila tidak ada, sel tersebut dilewati dan sel lain tetap berjalan.
- Bila ada angka yang tidak cocok, eksekusi berhenti dengan `AssertionError: ASERSI GAGAL: ...`. Sel ringkasan di bagian akhir mencetak status seluruh 52 pemeriksaan.

## Cakupan

Repositori ini memuat data dan analisis data. Skrip pelatihan, pencarian hyperparameter, dan penggerak eksperimen tidak disertakan; notebook menghitung ulang angka naskah langsung dari berkas mentah yang tersimpan di `outputs_tahap2/` (misalnya `prediksi_tahap2.csv`, `log_kandidat/*.csv`, `hyperparams_tahap2.csv`, `mae_per_ulangan.csv`).

## Kontak

Pekalongan Skripsi — <pekalonganskripsi@gmail.com>
