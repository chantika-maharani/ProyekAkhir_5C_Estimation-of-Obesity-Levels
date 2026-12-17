# Proyek Akhir Pembelajaran Mesin

## Analisis Klastering Tingkat Obesitas Berdasarkan Kebiasaan Makan dan Aktivitas Fisik Menggunakan K-Means

Proyek ini merupakan tugas akhir mata kuliah **Pembelajaran Mesin** kelas **Informatika 5C**. Proyek bertujuan melakukan analisis klastering terhadap data kebiasaan makan dan aktivitas fisik menggunakan algoritma **K-Means** untuk membentuk kelompok dengan karakteristik yang berbeda.

### Akses Proyek

**Aplikasi Web (Streamlit):**  
https://proyekakhir-obesity.streamlit.app/

**Repository GitHub:**  
[https://github.com/chantika-maharani/ProyekAkhir_5C_Estimation-of-Obesity-Levels]

**Dataset UCI Machine Learning Repository:**  
https://archive.ics.uci.edu/dataset/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition

---

## 1. Anggota Kelompok

| Nama | NIM | Bagian |
|---|---|---|
| Intan Fairuz Nur Asiyah | 2488010005 | Varian Elbow |
| Tiara Salsabila | 2488010045 | Varian Silhouette Score |
| Chantika Maharani | 2488010080 | Varian Davies-Bouldin Index |

**Kelas:** Informatika 5C

---

## 2. Deskripsi Proyek

Proyek ini menggunakan metode **unsupervised learning** dengan algoritma **K-Means Clustering** untuk mengelompokkan data berdasarkan kebiasaan makan dan aktivitas fisik.

Analisis dilakukan melalui beberapa tahap, yaitu:

1. Eksplorasi dataset.
2. Pembersihan dan praproses data.
3. Eksperimen beberapa varian penentuan jumlah klaster.
4. Perbandingan hasil varian.
5. Pemilihan fitur.
6. Pembentukan model K-Means akhir.
7. Profiling dan pemberian nama pada setiap segmen.
8. Implementasi model ke dalam aplikasi web menggunakan Streamlit.

Model akhir digunakan untuk menentukan **segmen karakteristik pengguna**, bukan untuk memprediksi diagnosis medis atau menentukan status obesitas seseorang secara klinis.

---

## 3. Dataset

Dataset yang digunakan adalah **Estimation of Obesity Levels Based on Eating Habits and Physical Condition** dari **UCI Machine Learning Repository**.

**Sumber dataset:**  
https://archive.ics.uci.edu/dataset/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition

### Kondisi Dataset

- Jumlah data awal: **2.111 baris**
- Jumlah atribut: **17 kolom**
- Missing value: **0**
- Data duplikat: **24 baris**
- Data setelah pembersihan: **2.087 baris**

Data kemudian diproses sebelum digunakan dalam pemodelan klastering.

---

## 4. Praproses Data

Tahapan praproses meliputi:

- Pemeriksaan struktur dan tipe data.
- Pemeriksaan missing value.
- Pemeriksaan data duplikat.
- Penghapusan data duplikat.
- Pemilihan atribut yang relevan.
- Standardisasi fitur menggunakan `StandardScaler`.

Standardisasi dilakukan agar setiap fitur memiliki skala yang sebanding sebelum digunakan oleh K-Means.

---

## 5. Eksperimen Varian

Proyek membandingkan beberapa pendekatan untuk menentukan jumlah klaster dan konfigurasi model.

### Varian 1 — Metode Elbow

Menggunakan metode **Elbow** untuk melihat perubahan nilai inertia pada beberapa nilai `k`.

Hasil:

- Fitur: `Age`, `Height`, `Weight`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`
- `k` yang digunakan: **5**
- Silhouette Score: **0.1637**
- Inertia: **10573.22**

### Varian 2 — Silhouette Score

Menggunakan **Silhouette Score** untuk membandingkan kualitas pemisahan klaster.

Hasil utama:

- Fitur: `FAVC`, `FCVC`, `CAEC`, `FAF`, `TUE`
- `k` berdasarkan Silhouette Score: **2**
- Silhouette Score: **0.4060**
- Davies-Bouldin Index: **1.2397**
- Inertia: **8264.52**

### Varian 3 — Davies-Bouldin Index

Menggunakan **Davies-Bouldin Index (DBI)** dengan kriteria nilai yang lebih rendah.

Hasil:

- Fitur: `Age`, `Height`, `Weight`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`
- `k` berdasarkan DBI: **10**
- DBI: **1.6492**
- Silhouette Score: **0.1844**
- Inertia: **8099.38**

Hasil ketiga varian kemudian dibandingkan sebagai dasar pembahasan dan pengambilan keputusan kelompok.

---

## 6. Model Akhir

Berdasarkan keputusan kelompok, model akhir menggunakan **K-Means dengan 5 klaster**.

### Konfigurasi Model

| Komponen | Nilai |
|---|---|
| Algoritma | K-Means |
| Jumlah klaster (`k`) | 5 |
| Fitur | `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE` |
| `random_state` | 42 |
| `n_init` | 20 |
| Standardisasi | `StandardScaler` |
| Scikit-learn | 1.6.1 |

### Evaluasi Model

| Metrik | Nilai |
|---|---:|
| Silhouette Score | **0.2039** |
| Davies-Bouldin Index | **1.4021** |
| Inertia | **5743.54** |

Nilai tersebut digunakan untuk menggambarkan kualitas hasil pengelompokan pada model akhir.

---

## 7. Fitur Model Akhir

Model akhir menggunakan lima fitur berikut:

| Fitur | Keterangan |
|---|---|
| `FCVC` | Frekuensi konsumsi sayur |
| `NCP` | Jumlah waktu makan utama per hari |
| `CH2O` | Konsumsi air putih harian |
| `FAF` | Frekuensi aktivitas fisik |
| `TUE` | Waktu penggunaan perangkat teknologi |

Pemilihan fitur dilakukan melalui tahap pemilihan fitur. Pada hasil akhir, himpunan fitur yang digunakan pada aplikasi adalah **Himpunan B** karena konfigurasi tersebut menggunakan jumlah input yang sesuai untuk implementasi aplikasi.

---

## 8. Hasil Segmentasi

Model akhir menghasilkan lima segmen dengan karakteristik sebagai berikut:

| Segmen | Karakteristik |
|---|---|
| Segmen 0 | FAF tinggi & NCP tinggi — aktif bergerak, makan teratur |
| Segmen 1 | NCP rendah & TUE rendah — jarang makan utama, layar rendah |
| Segmen 2 | FCVC rendah & NCP tinggi — kurang sayur, makan utama sering |
| Segmen 3 | FCVC tinggi & FAF rendah — tinggi sayur, kurang gerak |
| Segmen 4 | TUE tinggi & FCVC rendah — layar tinggi, kurang sayur |

Nama segmen diberikan berdasarkan karakteristik fitur yang paling menonjol pada masing-masing hasil klaster.

---

## 9. Aplikasi Web

Model telah diimplementasikan ke dalam aplikasi berbasis **Streamlit**.

Aplikasi dapat diakses melalui:

https://proyekakhir-obesity.streamlit.app/

### Input Aplikasi

Pengguna memasukkan nilai:

- Frekuensi konsumsi sayur (`FCVC`)
- Jumlah waktu makan utama (`NCP`)
- Konsumsi air putih (`CH2O`)
- Frekuensi aktivitas fisik (`FAF`)
- Waktu penggunaan perangkat teknologi (`TUE`)

### Alur Prediksi

```text
Input Pengguna
      ↓
Validasi Nilai
      ↓
StandardScaler
      ↓
Model K-Means
      ↓
Penentuan Segmen
      ↓
Karakteristik Segmen
      ↓
Saran Tindakan
```

Aplikasi menggunakan model yang telah disimpan dan **tidak melakukan pelatihan ulang model ketika aplikasi dijalankan**.

---

## 10. Struktur Repository

```text
ProyekAkhir_5C_Estimation-of-Obesity-Levels/
│
├── Notebook/
│   ├── 01_eksplorasi.ipynb
│   ├── 01_penyiapan_data_.ipynb
│   ├── 02_praproses.ipynb
│   ├── 03_varian_1.ipynb
│   ├── 03_varian_2.ipynb
│   ├── 03_varian_3.ipynb
│   ├── 04_perbandingan.ipynb
│   └── 06_aplikasi.ipynb
│
├── data/
│   ├── raw.csv
│   ├── obesity_uci_544.csv
│   ├── data_bersih.csv
│   ├── data_preprocessed.csv
│   ├── hasil_klaster.csv
│   ├── keputusan_k.json
│   ├── pemilihan_fitur.json
│   ├── tabel_perbandingan.csv
│   ├── tabel_perbandingan.md
│   ├── contoh_nilai_masukan.csv
│   └── hasil_varian/
│
├── gambar/
│   ├── eda_distribusi_terbaru.png
│   ├── eda_korelasi_terbaru.png
│   ├── pemilihan_fitur.png
│   ├── varian1_elbow.png
│   ├── varian2_silhouette.png
│   └── varian3_davies_bouldin.png
│
├── laporan/
│   └── 00_proposal_dataset8.pdf
│
├── model/
│   ├── model.pkl
│   ├── scaler.pkl
│   ├── fitur.pkl
│   ├── segmen.json
│   ├── model_kmeans_varian2.pkl
│   └── model_varian_3_kmeans.pkl
│
├── app.py
├── alat.py
└── requirements.txt
```

---

## 11. Instalasi dan Menjalankan Aplikasi

Pastikan Python telah terpasang, kemudian instal library yang diperlukan:

```bash
pip install -r requirements.txt
```

Jalankan aplikasi dengan:

```bash
streamlit run app.py
```

Aplikasi kemudian dapat dibuka melalui alamat lokal yang diberikan oleh Streamlit.

---

## 12. Dependencies

Library utama yang digunakan:

```text
streamlit
scikit-learn==1.6.1
pandas
joblib
```

---

## 13. File Penting

| File | Fungsi |
|---|---|
| `app.py` | Menjalankan aplikasi Streamlit |
| `alat.py` | Berisi fungsi pendukung pengolahan dan pemodelan |
| `model/model.pkl` | Model K-Means akhir |
| `model/scaler.pkl` | Scaler yang digunakan pada model |
| `model/fitur.pkl` | Daftar fitur model akhir |
| `model/segmen.json` | Informasi karakteristik dan nama segmen |
| `data/data_bersih.csv` | Dataset setelah pembersihan |
| `data/hasil_klaster.csv` | Hasil klastering |
| `data/keputusan_k.json` | Keputusan jumlah klaster |
| `data/pemilihan_fitur.json` | Hasil pemilihan fitur |
| `Notebook/` | Seluruh proses eksplorasi, praproses, eksperimen, perbandingan, dan aplikasi |

---

## 14. Kesimpulan

Proyek ini menerapkan **K-Means Clustering** untuk mengelompokkan data berdasarkan kebiasaan makan dan aktivitas fisik. Setelah melalui tahap eksplorasi, praproses, eksperimen beberapa varian, perbandingan, dan pemilihan fitur, model akhir menggunakan **5 klaster dengan lima fitur utama**, yaitu `FCVC`, `NCP`, `CH2O`, `FAF`, dan `TUE`.

Model kemudian diimplementasikan ke dalam aplikasi Streamlit sehingga pengguna dapat memasukkan karakteristiknya dan memperoleh hasil segmentasi berdasarkan model yang telah dilatih.

**Repository:**  
[https://github.com/chantika-maharani/ProyekAkhir_5C_Estimation-of-Obesity-Levels]

**Aplikasi:**  
https://proyekakhir-obesity.streamlit.app/

**Dataset:**  
https://archive.ics.uci.edu/dataset/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition
