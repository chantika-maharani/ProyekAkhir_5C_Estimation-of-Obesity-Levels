## Perbandingan Tiga Kriteria Penentuan k

Ketiga varian memakai himpunan fitur dan penskalaan yang sama, sehingga yang dibandingkan benar-benar kriteria pemilihan k.

| Varian   | Dikerjakan   | Kriteria             | Cara memilih             |   k terpilih |   Silhouette |   Davies-Bouldin |   Inertia |
|:---------|:-------------|:---------------------|:-------------------------|-------------:|-------------:|-----------------:|----------:|
| Varian 1 | Anggota 1    | Metode Elbow         | titik siku kurva inertia |            5 |       0.1637 |           1.8619 |  10573.2  |
| Varian 2 | Anggota 2    | Silhouette Score     | nilai tertinggi          |           10 |       0.1802 |           1.6552 |   8103.7  |
| Varian 3 | Anggota 3    | Davies-Bouldin Index | nilai terendah           |            9 |       0.1775 |           1.6348 |   8476.99 |

**k yang dipakai untuk model final: 10** (ketiga kriteria berbeda; dipakai k dengan Silhouette tertinggi).

> Kolom Inertia tidak dibandingkan antarbaris dengan k berbeda, karena inertia selalu turun ketika k bertambah.
