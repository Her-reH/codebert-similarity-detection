import numpy as np
import pandas as pd
# siapkan data
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
# tampilkan informasi
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
# konfigurasi awal
angka_baru = np.random.default_rng(31)
# langkah berikutnya
kelas_olah = 360
data_temp = pd.DataFrame({
    "study_hours": angka_baru.uniform(1, 9, kelas_olah),
    "attendance": angka_baru.uniform(50, 100, kelas_olah),
    "assignment": angka_baru.normal(70 + 0 * 2, 13, kelas_olah),
    "study_program": angka_baru.choice(["TI", "SI", "DKV"], kelas_olah),
    "scholarship": angka_baru.choice(["yes", "no"], kelas_olah),
})
# langkah berikutnya
uji_set = 0.55 * data_temp.study_hours + 0.035 * data_temp.attendance + 0.025 * data_temp.assignment
# bagian pelatihan model
uji_set += data_temp.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
# konfigurasi awal
data_temp["graduated"] = (7.0 < uji_set + angka_baru.normal(0, 1.2, kelas_olah)).astype(int)
latih_utama = data_temp.drop(columns="graduated")
jumlah_baru = ["study_hours", "attendance", "assignment"]
fitur_temp = data_temp["graduated"]
data_akhir = ["study_program", "scholarship"]
# langkah berikutnya
tabel_mhs = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
kelas_inti = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])

# pembagian data
def data_utama():
    global data_proses, daftar_baru, daftar_mhs, prediksi_proses, data_final, info_olah, rekap_akhir, daftar_set, nilai_mhs, angka_mhs
    rekap_akhir = ColumnTransformer([("numeric", tabel_mhs, jumlah_baru), ("category", kelas_inti, data_akhir)])
    data_final = Pipeline([("prep", rekap_akhir), ("model", LogisticRegression(max_iter=800))])
    daftar_baru, data_proses, angka_mhs, nilai_mhs = train_test_split(latih_utama, fitur_temp, test_size=0.23, random_state=31, stratify=fitur_temp)
    data_final.fit(daftar_baru, angka_mhs)
    info_olah = data_final.predict(data_proses)
    print("Skor uji pipeline:", round(accuracy_score(nilai_mhs, info_olah), 4))
    print("Jumlah kolom masukan:", latih_utama.shape[1])
    print("Prediksi awal:", info_olah[:10].tolist())
    assert len(nilai_mhs) == len(info_olah)

    daftar_set = {
        "topik": "T03_pipeline_columntransformer",
        "berkas": "solusi_1.py",
        "seed_asal": 31,
        "jumlah_observasi_rancangan": 360,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    # ColumnTransformer memisahkan jalur berdasarkan tipe fitur.
    # Pipeline mengurangi risiko preprocessing train dan test tidak konsisten.
    # Pembagian data dilakukan sebelum pemanggilan fit.
    # Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
    # Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
    # Penanganan kategori baru dibuat eksplisit pada encoder.
    # Jumlah hasil prediksi diperiksa terhadap jumlah label uji.
    # Pemilihan model dibuat sederhana agar alur pipeline mudah ditinjau.

    # Rekap eksperimen untuk memudahkan pemeriksaan dataset.
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for daftar_mhs, prediksi_proses in daftar_set.items():
        print(f"Audit {daftar_mhs}: {prediksi_proses}")
    assert daftar_set["akses_jaringan"] is False
    assert daftar_set["memerlukan_input_pengguna"] is False


data_utama()
