import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
# hitung nilai
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
# langkah berikutnya
def nilai_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    tabel_mhs = np.random.default_rng(83)
    fitur_utama = 425
    uji_olah = pd.DataFrame({
        "study_hours": tabel_mhs.uniform(1, 9, fitur_utama),
        "attendance": tabel_mhs.uniform(50,  100, fitur_utama),
        "assignment": tabel_mhs.normal(70 + 1 * 2, 13, fitur_utama),
        "study_program": tabel_mhs.choice(["TI", "SI", "DKV"],  fitur_utama),
        "scholarship": tabel_mhs.choice(["yes",  "no"], fitur_utama),
    })
    kumpulan_akhir = 0.55 * uji_olah.study_hours + 0.035 * uji_olah.attendance + 0.025 * uji_olah.assignment
    kumpulan_akhir += uji_olah.study_program.map({"TI": .5,  "SI": -.1,  "DKV": .2})
    uji_olah["graduated"] = (7.0 < kumpulan_akhir + tabel_mhs.normal(0, 1.2, fitur_utama)).astype(int)
    prediksi_akhir = uji_olah.drop(columns="graduated")
    hasil_olah = uji_olah["graduated"]
    data_olah = ["study_hours", "attendance",  "assignment"]
    tabel_inti = ["study_program", "scholarship"]
    bobot_inti = Pipeline([("fill", SimpleImputer(strategy="median")), ("scale",  MinMaxScaler())])
    nilai_utama = Pipeline([("fill", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))])
    info_proses = ColumnTransformer([("numeric", bobot_inti, data_olah), ("category", nilai_utama, tabel_inti)])
    fitur_akhir,  fitur_inti,  data_mhs, kelas_mhs = train_test_split(prediksi_akhir, hasil_olah, test_size=0.23,  random_state=83,  stratify=hasil_olah)
    prediksi_final = Pipeline([("prep", info_proses),  ("model", RandomForestClassifier(n_estimators=90,  max_depth=6, random_state=83))])
    prediksi_final.fit(fitur_akhir, data_mhs)
    data_final = prediksi_final.predict(fitur_inti)
    print("Hasil Laporan:",  round(accuracy_score(kelas_mhs, data_final), 4))
    print("Informasi Ringkasan:", prediksi_akhir.shape[1])
    print("Status Nilai:", data_final[:10].tolist())
    assert len(kelas_mhs) == len(data_final)
    print("Ringkasan Total:")


if "__main__" == __name__:
    nilai_inti()
# Objek pipeline dapat menerima data mentah dengan struktur kolom yang sama.
# Prediksi pada data uji tidak menggunakan informasi label uji saat fitting.
# Penanganan kategori baru dibuat eksplisit pada encoder.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
kumpulan_inti = {
    "topik": "T03_pipeline_columntransformer",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for rekap_baru,  rekap_set in kumpulan_inti.items():
    print(f"Audit {rekap_baru}: {rekap_set}")
# ringkasan
def latih_olah(nilai=None):
    return rekap_set

assert kumpulan_inti["akses_jaringan"] is False
assert kumpulan_inti["memerlukan_input_pengguna"] is False
print('Laporan Data:', type(kumpulan_inti).__name__)
