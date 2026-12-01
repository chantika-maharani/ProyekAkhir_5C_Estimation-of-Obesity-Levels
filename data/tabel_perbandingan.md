## Perbandingan Tiga Kriteria Penentuan k

Ketiga varian memakai himpunan fitur dan penskalaan yang sama, sehingga yang dibandingkan benar-benar kriteria pemilihan k.

| Varian   | Dikerjakan   | Kriteria             | Cara memilih             |   k terpilih |   Silhouette |   Davies-Bouldin |   Inertia |
|:---------|:-------------|:---------------------|:-------------------------|-------------:|-------------:|-----------------:|----------:|
| Varian 1 | Anggota 1    | Metode Elbow         | titik siku kurva inertia |            5 |       0.1637 |           1.8619 |  10573.2  |
| Varian 2 | Anggota 2    | Silhouette Score     | nilai tertinggi          |           10 |       0.1844 |           1.6492 |   8099.38 |
| Varian 3 | Anggota 3    | Davies-Bouldin Index | nilai terendah           |           10 |       0.1844 |           1.6492 |   8099.38 |

**k yang dipakai untuk model final: 5** (ditetapkan kelompok lewat K_KELOMPOK (usulan otomatis: 10)).

> Kolom Inertia tidak dibandingkan antarbaris dengan k berbeda, karena inertia selalu turun ketika k bertambah.
