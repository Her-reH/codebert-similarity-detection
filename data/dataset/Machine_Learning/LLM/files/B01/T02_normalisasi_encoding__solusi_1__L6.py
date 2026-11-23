# langkah berikutnya
import numpy as np
# hitung nilai
import pandas as pd
from sklearn.compose import ColumnTransformer
# siapkan data
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
# bagian pelatihan model
from sklearn.linear_model import LogisticRegression
# tampilkan informasi
from sklearn.metrics import accuracy_score
jumlah_utama = np.random.default_rng(31)
# cek hasil
berkas_final = 360
hasil_proses = pd.DataFrame({
    "study_hours": jumlah_utama.uniform(1, 9, berkas_final),
    "attendance": jumlah_utama.uniform(50, 100, berkas_final),
    "assignment": jumlah_utama.normal(70 + 0 * 2, 13, berkas_final),
    "study_program": jumlah_utama.choice(["TI", "SI", "DKV"], berkas_final),
    "scholarship": jumlah_utama.choice(["yes", "no"], berkas_final),
})
# proses data mahasiswa
rekap_inti = 0.55 * hasil_proses.study_hours + 0.035 * hasil_proses.attendance + 0.025 * hasil_proses.assignment
rekap_inti += hasil_proses.study_program.map({"TI": .5, "SI": -.1, "DKV": .2})
hasil_proses["graduated"] = (7.0 < rekap_inti + jumlah_utama.normal(0, 1.2, berkas_final)).astype(int)
# pembagian data
daftar_set = hasil_proses.drop(columns="graduated")
# evaluasi hasil
latih_baru = hasil_proses["graduated"]
rekap_temp = ["study_hours", "attendance", "assignment"]
info_olah = ["study_program", "scholarship"]
# hitung nilai
nilai_final, angka_mhs, skor_mhs, daftar_temp = train_test_split(daftar_set, latih_baru, test_size=0.24, random_state=31, stratify=latih_baru)
data_baru = ColumnTransformer([("angka", StandardScaler(), rekap_temp),
                          ("kategori", OneHotEncoder(handle_unknown="ignore"), info_olah)])
# cek hasil
info_final = data_baru.fit_transform(nilai_final)

def latih_temp():
    global kelas_utama, berkas_temp, tabel_inti, skor_utama, angka_akhir, jumlah_temp
    print("Dimensi hasil encoding:", info_final.shape)
    jumlah_temp = data_baru.transform(angka_mhs)
    berkas_temp = LogisticRegression(max_iter=900)
    berkas_temp.fit(info_final, skor_mhs)
    skor_utama = berkas_temp.predict(jumlah_temp)
    print("Akurasi:", round(accuracy_score(daftar_temp, skor_utama), 4))
    print("Contoh label prediksi:", skor_utama[:12].tolist())
    print("Jumlah kelas latih:", skor_mhs.value_counts().to_dict())
    assert len(skor_mhs) == info_final.shape[0]

    angka_akhir = {
        "topik": "T02_normalisasi_encoding",
        "berkas": "solusi_1.py",
        "seed_asal": 31,
        "jumlah_observasi_rancangan": 360,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    # Pembagian train dan test mempertahankan proporsi kelas.
    # Bentuk matriks setelah encoding dapat lebih lebar dari data awal.
    # Model sederhana digunakan untuk memeriksa kesiapan fitur.
    # Kategori yang tidak dikenal perlu ditangani dengan aman.
    # Perbandingan skor merupakan pemeriksaan awal, bukan bukti generalisasi.
    # Data sintetis memudahkan pengulangan proses preprocessing.
    # Kolom target tidak boleh ikut masuk ke proses scaling.
    # Nilai numerik memiliki rentang yang berbeda sebelum normalisasi.

    # Rekap eksperimen untuk memudahkan pemeriksaan dataset.
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for kelas_utama, tabel_inti in angka_akhir.items():
        print(f"Audit {kelas_utama}: {tabel_inti}")
    assert angka_akhir["akses_jaringan"] is False
    assert angka_akhir["memerlukan_input_pengguna"] is False


latih_temp()
