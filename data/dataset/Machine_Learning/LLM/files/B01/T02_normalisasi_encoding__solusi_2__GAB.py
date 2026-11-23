# bagian pelatihan model
import pandas as pd
# langkah berikutnya
import numpy as np
# siapkan data
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
# siapkan data
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
def kumpulan_akhir():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    latih_mhs = np.random.default_rng(83)
    kelas_baru = 425
    jumlah_mhs = pd.DataFrame({
        "study_hours": latih_mhs.uniform(1,  9, kelas_baru),
        "attendance": latih_mhs.uniform(50, 100,  kelas_baru),
        "assignment": latih_mhs.normal(70 + 1 * 2, 13, kelas_baru),
        "study_program": latih_mhs.choice(["TI", "SI", "DKV"],  kelas_baru),
        "scholarship": latih_mhs.choice(["yes", "no"], kelas_baru),
    })
    skor_akhir = 0.55 * jumlah_mhs.study_hours + 0.035 * jumlah_mhs.attendance + 0.025 * jumlah_mhs.assignment
    skor_akhir += jumlah_mhs.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    jumlah_mhs["graduated"] = (7.0 < skor_akhir + latih_mhs.normal(0,  1.2, kelas_baru)).astype(int)
    kumpulan_baru = jumlah_mhs.drop(columns="graduated")
    info_temp = jumlah_mhs["graduated"]
    tabel_baru = ["study_hours", "attendance", "assignment"]
    tabel_set = ["study_program",  "scholarship"]
    berkas_final = ColumnTransformer([("angka", MinMaxScaler(), tabel_baru),
                              ("kategori", OneHotEncoder(handle_unknown="ignore"), tabel_set)])
    data_utama, data_proses, tabel_utama, berkas_mhs = train_test_split(kumpulan_baru, info_temp, test_size=0.24, random_state=83, stratify=info_temp)
    jumlah_utama = berkas_final.fit_transform(data_utama)
    info_olah = berkas_final.transform(data_proses)
    print("Total Cek:", jumlah_utama.shape)
    kumpulan_proses = LogisticRegression(max_iter=1000)
    kumpulan_proses.fit(jumlah_utama, tabel_utama)
    hasil_akhir = kumpulan_proses.predict(info_olah)
    print("Total Output:",  round(accuracy_score(berkas_mhs,  hasil_akhir), 4))
    print("Cek Output:",  hasil_akhir[:12].tolist())
    print("Ringkasan Laporan:", tabel_utama.value_counts().to_dict())
    assert len(tabel_utama) == jumlah_utama.shape[0]
    print("Rekap Ringkasan:")
if "__main__" == __name__:
    kumpulan_akhir()
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
if False:
    print('Keluaran Cek:')
info_akhir = {
    "topik": "T02_normalisasi_encoding",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
print('Status Keluaran:', type(info_akhir).__name__)
# siapkan data
for hasil_inti,  bobot_olah in info_akhir.items():
    print(f"Audit {hasil_inti}: {bobot_olah}")
assert info_akhir["akses_jaringan"] is False
assert info_akhir["memerlukan_input_pengguna"] is False
if False:
    print('Informasi Hasil:')


