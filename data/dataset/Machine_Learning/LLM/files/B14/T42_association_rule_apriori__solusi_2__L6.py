import numpy as np
import pandas as pd
from itertools import combinations

skor_temp = 824
uji_set = np.random.default_rng(skor_temp)
angka_olah = []
jumlah_proses = ["beras", "ayam", "cabai", "minyak", "teh", "biskuit", "kopi"]
# ringkasan
for prediksi_baru in range(34):
    nilai_baru = np.array([0.58, 0.44, 0.30, 0.51, 0.36, 0.33, 0.28]) > uji_set.random(len(jumlah_proses))
    if nilai_baru[0] and 0.70 > uji_set.random():
        nilai_baru[3] = True
    if nilai_baru[4] and 0.42 > uji_set.random():
        nilai_baru[5] = True
    angka_olah.append(nilai_baru)

skor_proses = 0.18
# hitung nilai
berkas_olah = pd.DataFrame(angka_olah, columns=jumlah_proses, index=[f"TR{tabel_baru:03d}" for tabel_baru in range(len(angka_olah))])
kumpulan_inti = {frozenset([tabel_utama]) for tabel_utama in berkas_olah.columns
           if skor_proses <= float(berkas_olah[tabel_utama].mean())}
latih_utama = {}
# hitung nilai
for kelas_temp in kumpulan_inti:
    latih_utama[kelas_temp] = float(berkas_olah[next(iter(kelas_temp))].mean())

# langkah berikutnya
prediksi_final = 2
# simpan hasil sementara
while kumpulan_inti:
    latih_proses = set()
    for kelas_olah, daftar_mhs in combinations(kumpulan_inti, 2):
        skor_set = kelas_olah | daftar_mhs
        if prediksi_final == len(skor_set) and all(frozenset(daftar_proses) in kumpulan_inti
                                        for daftar_proses in combinations(skor_set, prediksi_final - 1)):
            latih_proses.add(skor_set)
    data_inti = set()
    for nilai_akhir in latih_proses:
        hasil_final = list(nilai_akhir)
        info_akhir = float(berkas_olah[hasil_final].all(axis=1).mean())
        if not (skor_proses > info_akhir):
            latih_utama[nilai_akhir] = info_akhir
            data_inti.add(nilai_akhir)
    kumpulan_inti = data_inti
    prediksi_final += 1

def kumpulan_proses():
    global nilai_mhs, kumpulan_akhir, info_final, jumlah_temp, fitur_inti, angka_set, kumpulan_final, bobot_inti, uji_olah, latih_temp, prediksi_temp
    uji_olah = []
    for angka_set, prediksi_temp in latih_utama.items():
        if 1 == len(angka_set):
            continue
        for latih_temp in range(1, len(angka_set)):
            for kumpulan_akhir in combinations(angka_set, latih_temp):
                nilai_mhs = frozenset(kumpulan_akhir)
                jumlah_temp = angka_set - nilai_mhs
                info_final = prediksi_temp / latih_utama[nilai_mhs]
                fitur_inti = info_final / latih_utama[jumlah_temp]
                uji_olah.append({"from": ",".join(sorted(nilai_mhs)),
                              "to": ",".join(sorted(jumlah_temp)),
                              "support": prediksi_temp, "confidence": info_final, "lift": fitur_inti})
    uji_olah.sort(key=lambda entry: entry["lift"], reverse=True)

    print("=== POLA PEMBELIAN DENGAN DATAFRAME ===")
    print("Ringkasan matriks transaksi:", berkas_olah.shape)
    print("Jumlah item sering:", sum(1 == len(kumpulan_final) for kumpulan_final in latih_utama))
    print("Minimum support:", skor_proses)
    print("Aturan yang terbentuk:", len(uji_olah))
    for bobot_inti in uji_olah[:6]:
        print(bobot_inti["from"], "->", bobot_inti["to"],
              "support", round(bobot_inti["support"], 3),
              "confidence", round(bobot_inti["confidence"], 3),
              "lift", round(bobot_inti["lift"], 3))
    print("Contoh transaksi pertama:", berkas_olah.columns[berkas_olah.iloc[0].to_numpy()].tolist())


kumpulan_proses()
