"""
app.py  --  Aplikasi web segmentasi kebiasaan makan & aktivitas fisik (Tahap 3)
---------------------------------------------------------
Menjalankan di komputer sendiri:
    pip install -r requirements.txt
    streamlit run app.py

Tiga aturan aplikasi yang dipatuhi berkas ini:
1. Satu kasus, bukan satu berkas. Pengguna mengisi nilai untuk satu baris
     data, lalu menerima satu jawaban. Tidak ada unggahan CSV.
2. Memberi informasi yang belum diketahui pengguna: segmen mana yang paling
     mirip dengan polanya, dan apa ciri segmen itu.
3. Memakai scaler yang disimpan, dengan transform. Model tidak dilatih
     ulang di dalam aplikasi.
"""
from __future__ import annotations

import json

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title='Segmentasi Kebiasaan K-Means',
    page_icon='🌿',
    layout='wide',
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #DDF0EC;
        }
        [data-testid="stSidebar"] {
            background-color: #C7E5DF;
        }
        [data-testid="stForm"] {
            background-color: #FFFFFF;
            padding: 1.4rem 1.6rem;
            border-radius: 14px;
            border: 1px solid #B7DDD5;
            box-shadow: 0 4px 14px rgba(15, 118, 110, 0.08);
        }
        [data-testid="stDataFrame"] {
            background-color: #FFFFFF;
            border-radius: 10px;
            padding: 0.25rem;
        }
        .ket-desimal {
            background-color: #EFF8F6;
            border-left: 4px solid #0F766E;
            padding: 0.65rem 0.9rem;
            border-radius: 8px;
            margin-bottom: 0.9rem;
            font-size: 0.92rem;
            color: #0F2926;
        }
        .panduan-baca {
            background-color: #F4FAF8;
            border: 1px solid #C8E6DF;
            padding: 0.65rem 0.9rem;
            border-radius: 8px;
            margin: 0.5rem 0 1rem 0;
            font-size: 0.9rem;
            color: #0F2926;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def muat():
    model = joblib.load('model/model.pkl')
    scaler = joblib.load('model/scaler.pkl')
    fitur = joblib.load('model/fitur.pkl')
    with open('model/segmen.json', encoding='utf-8') as f:
        info = json.load(f)
    return model, scaler, fitur, info


try:
    model, scaler, fitur, info = muat()
except FileNotFoundError:
    st.error(
        'Berkas model belum ada. Pastikan berkas di folder model/ '
        '(model.pkl, scaler.pkl, fitur.pkl, segmen.json) sudah tersedia '
        'atau jalankan notebook Tahap 3 terlebih dahulu.'
    )
    st.stop()

NAMA = info.get('nama_segmen', {})
# Saran tindakan diisi di sel 6.3. Dipakai .get agar aplikasi tetap berjalan
# pada segmen.json lama yang belum memuatnya.
TINDAKAN = info.get('tindakan_disarankan', {})
PROFIL = pd.DataFrame(info['profil_relatif'])      # baris fitur, kolom klaster
MASUKAN = {m['kolom']: m for m in info['masukan']}

# ---------------------------------------------------------------- sidebar
st.sidebar.header('Tentang model ini')
st.sidebar.metric('Jumlah segmen', info['k'])
st.sidebar.metric('Silhouette Score', f"{info['silhouette']:.3f}")
st.sidebar.metric('Jumlah fitur', len(fitur))
st.sidebar.caption(
    f"Dilatih pada {info['jumlah_baris']:,} baris data. Jumlah segmen dan "
    f"himpunan fitur ({info.get('himpunan_fitur', '-')}) ditetapkan lewat "
    f"{info.get('asal_keputusan', 'keputusan kelompok')}; "
    f"scikit-learn {info.get('versi_sklearn', '-')}."
)

# ----------------------------------------------------------------- header
st.title('Segmentasi Pola Kebiasaan Makan & Aktivitas Fisik')
st.write(
    'Isi data kebiasaan makan dan aktivitas fisik untuk **satu** individu. '
    'Aplikasi akan menunjukkan segmen mana yang paling mirip dengan pola '
    'tersebut, ciri khas segmennya, serta posisi nilai yang Anda isi '
    'dibanding rata-rata seluruh data.'
)
st.markdown(
    '<div class="ket-desimal">'
    '<b>Cara mengisi angka:</b> Angka bawaan di kotak adalah <b>rata-rata '
    'data survei</b>. Anda boleh mengetik angka bulat (misalnya <code>2</code> '
    'atau <code>3</code>) maupun desimal selama masih berada di rentang tiap '
    'kotak. Format <code>%.2f</code> dipakai agar selaras dengan data pelatihan '
    'survei dan perhitungan model.'
    '</div>',
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------- form
with st.form('satu_kasus'):
    st.subheader('Data satu individu')
    kolom = st.columns(3)
    nilai = {}
    for i, f in enumerate(fitur):
        m = MASUKAN[f]
        judul = f"{m['label']} ({m['satuan']})" if m['satuan'] else m['label']
        langkah = max((float(m['maks']) - float(m['min'])) / 100, 0.001)
        min_v = float(m['min'])
        maks_v = float(m['maks'])
        rata_v = float(m['rata'])
        keterangan_skala = (
            f"Nilai mengikuti skala/data survei pelatihan (rentang: "
            f"{min_v:,.2f} sampai {maks_v:,.2f}; rata-rata data: {rata_v:,.2f}). "
            f"Boleh ketik angka bulat atau desimal di dalam rentang tersebut."
        )
        with kolom[i % 3]:
            nilai[f] = st.number_input(
                judul,
                min_value=min_v,
                max_value=maks_v,
                value=float(m['awal']),
                step=float(langkah),
                format='%.2f',
                help=keterangan_skala,
            )
            st.caption(
                f"Rentang: {min_v:.2f}–{maks_v:.2f} | Rata-rata survei: {rata_v:.2f}"
            )
    kirim = st.form_submit_button('Tentukan segmen', use_container_width=True)

# ------------------------------------------------------------------ hasil
if kirim:
    X = pd.DataFrame([nilai])[fitur]      # urutan kolom dari fitur.pkl
    X_skala = scaler.transform(X)         # transform, BUKAN fit_transform
    klaster = int(model.predict(X_skala)[0])
    k_str = str(klaster)

    nama_terpilih = NAMA.get(k_str, f'Segmen {klaster}')
    st.success(f'Segmen {klaster} — {nama_terpilih}')

    saran = TINDAKAN.get(k_str, '')
    if saran:
        st.markdown(f'**Saran tindakan:** {saran}')

    st.markdown(
        '<div class="panduan-baca">'
        '<b>Cara membaca kolom Simpangan (z-score):</b> '
        '<code>0</code> berarti sama dengan rata-rata seluruh data; '
        '<b>positif (+)</b> berarti di atas rata-rata (lebih sering/tinggi); '
        '<b>negatif (-)</b> berarti di bawah rata-rata (lebih jarang/rendah).'
        '</div>',
        unsafe_allow_html=True,
    )

    kiri, kanan = st.columns(2)

    with kiri:
        st.subheader('Ciri khas segmen ini')
        st.caption(
            'Simpangan rata-rata anggota segmen ini terhadap rata-rata '
            'seluruh data (dalam satuan simpangan baku).'
        )
        ciri = PROFIL[k_str].sort_values(key=abs, ascending=False).head(6)
        st.dataframe(
            pd.DataFrame({
                'Ciri': [MASUKAN[f]['label'] for f in ciri.index],
                'Simpangan': ciri.to_numpy().round(2),
                'Arah': [
                    'di atas rata-rata' if v > 0 else 'di bawah rata-rata'
                    for v in ciri
                ],
            }),
            hide_index=True,
            use_container_width=True,
        )

    with kanan:
        st.subheader('Posisi nilai yang Anda isi')
        st.caption(
            'Posisi angka yang baru Anda masukkan dibanding rata-rata '
            'seluruh data.'
        )
        posisi = []
        for f in fitur:
            m = MASUKAN[f]
            z = (nilai[f] - m['rata']) / m['sd'] if m['sd'] else 0.0
            posisi.append({
                'Ciri': m['label'],
                'Nilai': round(float(nilai[f]), 2),
                'Simpangan': round(float(z), 2),
            })
        pos = pd.DataFrame(posisi)
        pos = pos.reindex(
            pos['Simpangan'].abs().sort_values(ascending=False).index
        ).head(6)
        st.dataframe(pos, hide_index=True, use_container_width=True)

    st.subheader('Seluruh segmen')
    st.caption('Kolom yang sedang terpilih ditandai pada judulnya.')
    tampil = PROFIL.copy()
    tampil.index = [MASUKAN[f]['label'] for f in tampil.index]
    tampil.columns = [
        f'Segmen {c}' + (' (terpilih)' if int(c) == klaster else '')
        for c in tampil.columns
    ]
    tampil_reset = tampil.reset_index().rename(columns={'index': 'Kebiasaan / Fitur'})
    st.dataframe(tampil_reset, hide_index=True, use_container_width=True)

    for nomor, nm in NAMA.items():
        jml = info['jumlah_anggota'][nomor]
        baris = (
            f"**Segmen {nomor} — {nm}**  \n"
            f"{jml:,} responden "
            f"({jml / info['jumlah_baris'] * 100:.1f}% dari data pelatihan)"
        )
        if TINDAKAN.get(nomor):
            baris += f"  \nSaran tindakan: {TINDAKAN[nomor]}"
        st.markdown(baris)

    if info.get('keterbatasan'):
        st.info(info['keterbatasan'])
else:
    st.caption(
        'Ubah nilai sesuai kebiasaan (boleh ketik angka bulat atau desimal), '
        'lalu tekan tombol **Tentukan segmen** untuk melihat hasilnya.'
    )