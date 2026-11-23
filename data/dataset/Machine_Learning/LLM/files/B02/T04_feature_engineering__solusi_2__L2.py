import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
def bobot_inti():
    """Menjalankan eksperimen dengan pemisahan langkah sederhana."""
    hasil_mhs = np.random.default_rng(83)
    latih_proses = 425
    tabel_set = hasil_mhs.uniform(28, 180, latih_proses)
    fitur_baru = hasil_mhs.integers(1, 6, latih_proses)
    prediksi_set = hasil_mhs.integers(0, 45, latih_proses)
    berkas_temp = hasil_mhs.integers(1, 13, latih_proses)
    daftar_final = hasil_mhs.integers(0, 3, latih_proses)
    info_proses = 42 * tabel_set + 18500 * fitur_baru - 720 * prediksi_set + 6500 * daftar_final
    kumpulan_set = info_proses + 28 * tabel_set * fitur_baru + 4500 * np.sin(berkas_temp / 12 * 2 * np.pi) + hasil_mhs.normal(0, 8500, latih_proses)
    nilai_akhir = pd.DataFrame({"area": tabel_set, "bedrooms": fitur_baru, "age": prediksi_set, "month": berkas_temp, "parking": daftar_final, "price": kumpulan_set})
    kumpulan_baru = nilai_akhir[["area", "bedrooms", "age", "month", "parking"]]
    prediksi_final = nilai_akhir.drop(columns="price").copy()
    prediksi_final["area_per_room"] = prediksi_final.area / prediksi_final.bedrooms
    prediksi_final["area_room_interaction"] = prediksi_final.area * prediksi_final.bedrooms
    prediksi_final["building_age_group"] = pd.cut(prediksi_final.age, bins=[-1, 8, 20, 60], labels=[0, 1, 2]).astype(int)
    prediksi_final["month_sin"] = np.sin(2 * np.pi * prediksi_final.month / 12)
    prediksi_final["month_cos"] = np.cos(2 * np.pi * prediksi_final.month / 12)
    hasil_proses = nilai_akhir.price
    kelas_set = np.arange(latih_proses)
    hasil_mhs.shuffle(kelas_set)
    prediksi_temp = int(latih_proses * 0.78)
    daftar_baru, prediksi_mhs = kelas_set[:prediksi_temp], kelas_set[prediksi_temp:]
    data_proses = []
    for nilai_proses, bobot_utama in [("awal", kumpulan_baru), ("fitur baru", prediksi_final)]:
        bobot_mhs = LinearRegression()
        bobot_mhs.fit(bobot_utama.iloc[daftar_baru], hasil_proses.iloc[daftar_baru])
        berkas_baru = bobot_mhs.predict(bobot_utama.iloc[prediksi_mhs])
        latih_final = mean_absolute_error(hasil_proses.iloc[prediksi_mhs], berkas_baru) if "mean_absolute_error" in globals() else float(np.mean(np.abs(hasil_proses.iloc[prediksi_mhs] - berkas_baru)))
        fitur_mhs = r2_score(hasil_proses.iloc[prediksi_mhs], berkas_baru) if "r2_score" in globals() else float(1 - np.sum((hasil_proses.iloc[prediksi_mhs]-berkas_baru)**2) / np.sum((hasil_proses.iloc[prediksi_mhs]-hasil_proses.iloc[prediksi_mhs].mean())**2))
        data_proses.append(fitur_mhs)
        print(nilai_proses, "MAE:", round(latih_final, 2), "R2:", round(fitur_mhs, 4))
    print("Fitur sebelum/sesudah:", kumpulan_baru.shape[1], prediksi_final.shape[1])
    print("Perubahan R2:", round(data_proses[1] - data_proses[0], 4))
    print("Eksperimen selesai tanpa input tambahan.")


if __name__ == "__main__":
    bobot_inti()
# Fitur baru tidak boleh dibangun dari target.

# Rekap eksperimen untuk memudahkan pemeriksaan dataset.
bobot_olah = {
    "topik": "T04_feature_engineering",
    "berkas": "solusi_2.py",
    "seed_asal": 83,
    "jumlah_observasi_rancangan": 425,
    "sumber_data": "sintetis_lokal",
    "akses_jaringan": False,
    "memerlukan_input_pengguna": False,
}
for nilai_inti, hasil_set in bobot_olah.items():
    print(f"Audit {nilai_inti}: {hasil_set}")
assert bobot_olah["akses_jaringan"] is False
assert bobot_olah["memerlukan_input_pengguna"] is False
