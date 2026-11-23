import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
def daftar_mhs():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    data_utama = np.random.default_rng(83)
    uji_temp = 425
    jumlah_proses = pd.DataFrame({
        "study_hours": data_utama.uniform(1, 9, uji_temp),
        "attendance": data_utama.uniform(50, 100, uji_temp),
        "assignment": data_utama.normal(70 + 1 * 2, 13, uji_temp),
        "study_program": data_utama.choice(["TI", "SI", "DKV"], uji_temp),
        "scholarship": data_utama.choice(["yes", "no"], uji_temp),
    })
    nilai_temp = 0.55 * jumlah_proses.study_hours + 0.035 * jumlah_proses.attendance + 0.025 * jumlah_proses.assignment
    nilai_temp += jumlah_proses.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    jumlah_proses["graduated"] = (nilai_temp + data_utama.normal(0, 1.2, uji_temp) > 7.0).astype(int)
    uji_proses = jumlah_proses.drop(columns="graduated")
    angka_olah = jumlah_proses["graduated"]
    jumlah_mhs = ["study_hours", "attendance", "assignment"]
    skor_set = ["study_program", "scholarship"]
    info_olah = ColumnTransformer([("angka", MinMaxScaler(), jumlah_mhs),
                              ("kategori", OneHotEncoder(handle_unknown="ignore"), skor_set)])
    latih_proses, prediksi_akhir, nilai_mhs, tabel_set = train_test_split(uji_proses, angka_olah, test_size=0.24, random_state=83, stratify=angka_olah)
    nilai_set = info_olah.fit_transform(latih_proses)
    prediksi_olah = info_olah.transform(prediksi_akhir)
    print("Dimensi hasil encoding:", nilai_set.shape)
    tabel_akhir = LogisticRegression(max_iter=1000)
    tabel_akhir.fit(nilai_set, nilai_mhs)
    berkas_inti = tabel_akhir.predict(prediksi_olah)
    print("Akurasi:", round(accuracy_score(tabel_set, berkas_inti), 4))
    print("Contoh label prediksi:", berkas_inti[:12].tolist())
    print("Jumlah kelas latih:", nilai_mhs.value_counts().to_dict())
    assert nilai_set.shape[0] == len(nilai_mhs)
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    daftar_mhs()
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
skor_baru = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for hasil_inti, kelas_akhir in skor_baru.items():
    print(f"Audit {hasil_inti}: {kelas_akhir}")
assert skor_baru["akses_jaringan"] is False
assert skor_baru["memerlukan_input_pengguna"] is False
