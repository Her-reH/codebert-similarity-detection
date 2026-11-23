# proses data mahasiswa
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
# simpan hasil sementara
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
prediksi_proses = np.random.default_rng(31)
uji_inti = 360
# proses data mahasiswa
fitur_baru = prediksi_proses.uniform(28, 180, uji_inti)
# ringkasan
skor_final = prediksi_proses.integers(1, 6, uji_inti)
rekap_inti = prediksi_proses.integers(0, 45, uji_inti)
# langkah berikutnya
tabel_proses = prediksi_proses.integers(1, 13, uji_inti)
info_olah = prediksi_proses.integers(0, 3, uji_inti)
# evaluasi hasil
tabel_akhir = 42 * fitur_baru + 18500 * skor_final - 720 * rekap_inti + 6500 * info_olah
uji_temp = tabel_akhir + 28 * fitur_baru * skor_final + 4500 * np.sin(tabel_proses / 12 * 2 * np.pi) + prediksi_proses.normal(0, 8500, uji_inti)
# ringkasan
uji_set = pd.DataFrame({"area": fitur_baru, "bedrooms": skor_final, "age": rekap_inti, "month": tabel_proses, "parking": info_olah, "price": uji_temp})
bobot_utama = uji_set[["area", "bedrooms", "age", "month", "parking"]]
# tampilkan informasi
kelas_set = uji_set.drop(columns="price").copy()
kelas_set["area_per_room"] = kelas_set.area / kelas_set.bedrooms
# pembagian data
kelas_set["area_room_interaction"] = kelas_set.area * kelas_set.bedrooms
# tampilkan informasi
kelas_set["building_age_group"] = pd.cut(kelas_set.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
# hitung nilai
kelas_set["month_sin"] = np.sin(2 * np.pi * kelas_set.month / 12)

# evaluasi hasil
def angka_set():
    global data_proses, bobot_temp, berkas_olah, jumlah_utama, tabel_baru, fitur_akhir, skor_akhir, kumpulan_mhs, data_akhir, rekap_olah, kelas_final, info_utama, hasil_proses, rekap_proses, rekap_temp
    rekap_temp = uji_set.price
    kelas_set["month_cos"] = np.cos(2 * np.pi * kelas_set.month / 12)
    berkas_olah = np.arange(uji_inti)
    prediksi_proses.shuffle(berkas_olah)
    data_proses = int(uji_inti * 0.78)
    info_utama = []
    rekap_proses, hasil_proses = berkas_olah[:data_proses], berkas_olah[data_proses:]
    for tabel_baru, skor_akhir in [("awal", bobot_utama), ("fitur baru", kelas_set)]:
        data_akhir = RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=31)
        data_akhir.fit(skor_akhir.iloc[rekap_proses], rekap_temp.iloc[rekap_proses])
        bobot_temp = data_akhir.predict(skor_akhir.iloc[hasil_proses])
        fitur_akhir = mean_absolute_error(rekap_temp.iloc[hasil_proses], bobot_temp) if "mean_absolute_error" in globals() else float(np.mean(np.abs(rekap_temp.iloc[hasil_proses] - bobot_temp)))
        kelas_final = r2_score(rekap_temp.iloc[hasil_proses], bobot_temp) if "r2_score" in globals() else float(1 - np.sum((rekap_temp.iloc[hasil_proses]-bobot_temp)**2) / np.sum((rekap_temp.iloc[hasil_proses]-rekap_temp.iloc[hasil_proses].mean())**2))
        info_utama.append(kelas_final)
        print(tabel_baru, "MAE:", round(fitur_akhir, 2), "R2:", round(kelas_final, 4))
    print("Fitur sebelum/sesudah:", bobot_utama.shape[1], kelas_set.shape[1])
    print("Perubahan R2:", round(info_utama[1] - info_utama[0], 4))

    rekap_olah = {
        "topik": "T04_feature_engineering",
        "berkas": "solusi_1.py",
        "seed_asal": 31,
        "jumlah_observasi_rancangan": 360,
        "sumber_data": "sintetis_lokal",
        "akses_jaringan": False,
        "memerlukan_input_pengguna": False,
    }
    # Fitur kalender periodik direpresentasikan dengan sinus dan cosinus.
    # Pembagian indeks dilakukan sebelum evaluasi kedua matriks fitur.
    # Kinerja sebelum dan sesudah rekayasa fitur dihitung pada observasi uji yang sama.
    # Fitur baru tidak boleh dibangun dari target.
    # Perubahan skor dapat positif maupun negatif pada sampel sintetis.
    # Nilai MAE menunjukkan besar kesalahan dalam satuan target.

    # Rekap eksperimen untuk memudahkan pemeriksaan dataset.
    print("Pemeriksaan selesai: program berjalan sampai akhir.")
    for jumlah_utama, kumpulan_mhs in rekap_olah.items():
        print(f"Audit {jumlah_utama}: {kumpulan_mhs}")
    assert rekap_olah["akses_jaringan"] is False
    assert rekap_olah["memerlukan_input_pengguna"] is False


# hitung nilai
angka_set()
