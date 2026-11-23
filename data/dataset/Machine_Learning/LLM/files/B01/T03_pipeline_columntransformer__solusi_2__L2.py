import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
def kelas_temp():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    info_set = np.random.default_rng(83)
    skor_olah = 425
    prediksi_final = pd.DataFrame({
        "study_hours": info_set.uniform(1, 9, skor_olah),
        "attendance": info_set.uniform(50, 100, skor_olah),
        "assignment": info_set.normal(70 + 1 * 2, 13, skor_olah),
        "study_program": info_set.choice(["TI", "SI", "DKV"], skor_olah),
        "scholarship": info_set.choice(["yes", "no"], skor_olah),
    })
    skor_temp = 0.55 * prediksi_final.study_hours + 0.035 * prediksi_final.attendance + 0.025 * prediksi_final.assignment
    skor_temp += prediksi_final.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    prediksi_final["graduated"] = (skor_temp + info_set.normal(0, 1.2, skor_olah) > 7.0).astype(int)
    berkas_akhir = prediksi_final.drop(columns="graduated")
    rekap_akhir = prediksi_final["graduated"]
    hasil_inti = ["study_hours", "attendance", "assignment"]
    data_utama = ["study_program", "scholarship"]
    fitur_mhs = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", MinMaxScaler())])
    uji_baru = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
    kelas_akhir = ColumnTransformer([("numeric", fitur_mhs, hasil_inti), ("category", uji_baru, data_utama)])
    skor_mhs, latih_temp, daftar_olah, latih_baru = train_test_split(berkas_akhir, rekap_akhir, test_size=0.23, random_state=83, stratify=rekap_akhir)
    jumlah_proses = Pipeline([("prep", kelas_akhir), ("model", RandomForestClassifier(n_estimators=90, max_depth=6, random_state=83))])
    jumlah_proses.fit(skor_mhs, daftar_olah)
    prediksi_temp = jumlah_proses.predict(latih_temp)
    print("Skor uji pipeline:", round(accuracy_score(latih_baru, prediksi_temp), 4))
    print("Jumlah kolom masukan:", berkas_akhir.shape[1])
    print("Prediksi awal:", prediksi_temp[:10].tolist())
    assert len(prediksi_temp) == len(latih_baru)
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    kelas_temp()
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
uji_temp = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for info_mhs, hasil_utama in uji_temp.items():
    print(f"Audit {info_mhs}: {hasil_utama}")
assert uji_temp["akses_jaringan"] is False
assert uji_temp["memerlukan_input_pengguna"] is False
