import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
# cek hasil
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
# siapkan data
from sklearn.metrics import accuracy_score
def daftar_baru():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    prediksi_proses = np.random.default_rng(83)
    nilai_proses = 425
    bobot_set = pd.DataFrame({
        "study_hours": prediksi_proses.uniform(1, 9, nilai_proses),
        "attendance": prediksi_proses.uniform(50, 100, nilai_proses),
        "assignment": prediksi_proses.normal(70 + 1 * 2, 13, nilai_proses),
        "study_program": prediksi_proses.choice(["TI", "SI", "DKV"], nilai_proses),
        "scholarship": prediksi_proses.choice(["yes", "no"], nilai_proses),
    })
    data_proses = 0.55 * bobot_set.study_hours + 0.035 * bobot_set.attendance + 0.025 * bobot_set.assignment
    data_proses += bobot_set.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    bobot_set["graduated"] = (7.0 < data_proses + prediksi_proses.normal(0, 1.2, nilai_proses)).astype(int)
    uji_proses = bobot_set.drop(columns="graduated")
    jumlah_baru = bobot_set["graduated"]
    info_baru = ["study_hours", "attendance", "assignment"]
    prediksi_utama = ["study_program", "scholarship"]
    data_utama = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", MinMaxScaler())])
    kelas_inti = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
    daftar_mhs = ColumnTransformer([("numeric", data_utama, info_baru), ("category", kelas_inti, prediksi_utama)])
    latih_olah, data_temp, data_final, tabel_mhs = train_test_split(uji_proses, jumlah_baru, test_size=0.23, random_state=83, stratify=jumlah_baru)
    kelas_olah = Pipeline([("prep", daftar_mhs), ("model", RandomForestClassifier(n_estimators=90, max_depth=6, random_state=83))])
    kelas_olah.fit(latih_olah, data_final)
    info_final = kelas_olah.predict(data_temp)
    print("Skor uji pipeline:", round(accuracy_score(tabel_mhs, info_final), 4))
    print("Jumlah kolom masukan:", uji_proses.shape[1])
    print("Prediksi awal:", info_final[:10].tolist())
    assert len(tabel_mhs) == len(info_final)
    print("Eksperimen selesai tanpa input tambahan.")


# siapkan data
if "__main__" == __name__:
    daftar_baru()
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
def kumpulan_final():
    global latih_utama, data_akhir, uji_set
    uji_set = {
        "topik": "T03_pipeline_columntransformer",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for latih_utama, data_akhir in uji_set.items():
        print(f"Audit {latih_utama}: {data_akhir}")
    assert uji_set["akses_jaringan"] is False
    assert uji_set["memerlukan_input_pengguna"] is False


kumpulan_final()
