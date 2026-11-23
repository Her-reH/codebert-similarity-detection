import pandas as pd
import numpy as np
# cek hasil
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
# langkah berikutnya
from sklearn.linear_model import LogisticRegression
# hitung nilai
from sklearn.metrics import accuracy_score
def angka_mhs():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    tabel_inti = np.random.default_rng(83)
    bobot_inti = 425
    fitur_inti = pd.DataFrame({
        "study_hours": tabel_inti.uniform(1, 9, bobot_inti),
        "attendance": tabel_inti.uniform(50, 100, bobot_inti),
        "assignment": tabel_inti.normal(70 + 1 * 2, 13, bobot_inti),
        "study_program": tabel_inti.choice(["TI", "SI", "DKV"], bobot_inti),
        "scholarship": tabel_inti.choice(["yes", "no"], bobot_inti),
    })
    daftar_set = 0.55 * fitur_inti.study_hours + 0.035 * fitur_inti.attendance + 0.025 * fitur_inti.assignment
    daftar_set += fitur_inti.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
    fitur_inti["graduated"] = (7.0 < daftar_set + tabel_inti.normal(0, 1.2, bobot_inti)).astype(int)
    berkas_proses = fitur_inti.drop(columns="graduated")
    jumlah_utama = fitur_inti["graduated"]
    hasil_proses = ["study_hours", "attendance", "assignment"]
    fitur_mhs = ["study_program", "scholarship"]
    rekap_inti = ColumnTransformer([("angka", MinMaxScaler(), hasil_proses),
                              ("kategori", OneHotEncoder(handle_unknown="ignore"), fitur_mhs)])
    uji_mhs, nilai_baru, jumlah_temp, latih_temp = train_test_split(berkas_proses, jumlah_utama, test_size=0.24, random_state=83, stratify=jumlah_utama)
    data_baru = rekap_inti.fit_transform(uji_mhs)
    skor_utama = rekap_inti.transform(nilai_baru)
    print("Dimensi hasil encoding:", data_baru.shape)
    nilai_final = LogisticRegression(max_iter=1000)
    nilai_final.fit(data_baru, jumlah_temp)
    kelas_utama = nilai_final.predict(skor_utama)
    print("Akurasi:", round(accuracy_score(latih_temp, kelas_utama), 4))
    print("Contoh label prediksi:", kelas_utama[:12].tolist())
    print("Jumlah kelas latih:", jumlah_temp.value_counts().to_dict())
    assert len(jumlah_temp) == data_baru.shape[0]
    print("Eksperimen selesai tanpa input tambahan.")


# siapkan data
if "__main__" == __name__:
    angka_mhs()
# Kategori yang tidak dikenal perlu ditangani dengan aman.
# Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
# Data sintetis memudahkan pengulangan proses preprocessing.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
def rekap_temp():
    global daftar_proses, berkas_final, berkas_temp
    berkas_temp = {
        "topik": "T02_normalisasi_encoding",
        "berkas": "solusi_2.py",
        "seed_asal": 83,
        "jumlah_observasi_rancangan": 425,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    for daftar_proses, berkas_final in berkas_temp.items():
        print(f"Audit {daftar_proses}: {berkas_final}")
    assert berkas_temp["akses_jaringan"] is False
    assert berkas_temp["memerlukan_input_pengguna"] is False


# bagian pelatihan model
rekap_temp()
