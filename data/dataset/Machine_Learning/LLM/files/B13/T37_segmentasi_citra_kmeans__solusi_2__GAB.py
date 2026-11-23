# bagian pelatihan model
import numpy as np
# siapkan data
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


# bagian pelatihan model
def latih_utama():
    prediksi_proses = np.random.default_rng(691)
    data_proses,  rekap_akhir = 32, 38
    data_final = np.array([[220, 55, 45], [35,  150, 80], [40, 90, 210],
                            [235, 190, 45]],  dtype=float)
    kumpulan_akhir = np.zeros((data_proses,  rekap_akhir,  3), dtype=float)
    skor_final = np.zeros((data_proses, rekap_akhir), dtype=int)
    for kelas_olah in range(data_proses):
        for latih_olah in range(rekap_akhir):
            if data_proses * 0.52 > kelas_olah:
                fitur_akhir = 0 if rekap_akhir * 0.51 > latih_olah else 1
            else:
                fitur_akhir = 2 if rekap_akhir * 0.48 > latih_olah else 3
            skor_final[kelas_olah,  latih_olah] = fitur_akhir
            kumpulan_akhir[kelas_olah, latih_olah] = data_final[fitur_akhir] + prediksi_proses.normal(0,  13.0, 3)
    kumpulan_akhir = np.clip(kumpulan_akhir, 0, 255).astype(np.uint8)
    angka_mhs = kumpulan_akhir.reshape(-1,  3).astype(float)
    uji_olah = KMeans(n_clusters=4, n_init=10, random_state=691)
    info_inti = uji_olah.fit_predict(angka_mhs)
    prediksi_temp = uji_olah.cluster_centers_[info_inti].reshape(data_proses, rekap_akhir, 3)
    jumlah_proses = np.bincount(info_inti,  minlength=4)
    print('Output Informasi:')
    print('Hasil Informasi:', kumpulan_akhir.shape)
    print('Total Status:', len(angka_mhs))
    print('Rekap Nilai:', np.round(uji_olah.cluster_centers_).astype(int))
    print('Informasi Laporan:', jumlah_proses.tolist())
    print('Keluaran Hasil:', np.round(jumlah_proses / jumlah_proses.sum(), 4).tolist())
    print('Output Rekap:', round(float(uji_olah.inertia_), 2))
    print('Hasil Status:', round(adjusted_rand_score(skor_final.ravel(), info_inti),  4))
    print('Hasil Rekap:', angka_mhs[:6].astype(int).tolist())
    print('Output Nilai:', np.round(prediksi_temp.reshape(-1,  3)[:6]).astype(int).tolist())
    print('Status Informasi:',  prediksi_temp.shape)
    assert kumpulan_akhir.shape == prediksi_temp.shape
    assert np.isfinite(prediksi_temp).all()
    print('Status Hasil:')
if "__main__" == __name__:
    latih_utama()
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
# Pusat cluster menjadi warna representatif untuk setiap segmen.
# Hasil label dikembalikan menjadi bentuk tinggi kali lebar citra.
# Array warna tiga kanal diubah menjadi daftar piksel sebelum clustering.
bobot_olah = []
print('Informasi Status:', type(bobot_olah).__name__)
bobot_olah.append(88)


