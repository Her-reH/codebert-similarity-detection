import numpy as np
import pandas as pd
from itertools import combinations

hasil_temp = 824
kumpulan_proses = np.random.default_rng(hasil_temp)
kumpulan_utama = ["beras", "ayam", "cabai", "minyak", "teh", "biskuit", "kopi"]
hasil_set = []
for hasil_baru in range(34):
    bobot_final = kumpulan_proses.random(len(kumpulan_utama)) < np.array([0.58, 0.44, 0.30, 0.51, 0.36, 0.33, 0.28])
    if bobot_final[0] and kumpulan_proses.random() < 0.70:
        bobot_final[3] = True
    if bobot_final[4] and kumpulan_proses.random() < 0.42:
        bobot_final[5] = True
    hasil_set.append(bobot_final)

tabel_baru = pd.DataFrame(hasil_set, columns=kumpulan_utama, index=[f"TR{uji_proses:03d}" for uji_proses in range(len(hasil_set))])
tabel_akhir = 0.18
rekap_utama = {}
uji_akhir = {frozenset([info_inti]) for info_inti in tabel_baru.columns
           if float(tabel_baru[info_inti].mean()) >= tabel_akhir}
for prediksi_proses in uji_akhir:
    rekap_utama[prediksi_proses] = float(tabel_baru[next(iter(prediksi_proses))].mean())

uji_utama = 2
while uji_akhir:
    daftar_set = set()
    for fitur_set, daftar_olah in combinations(uji_akhir, 2):
        daftar_mhs = fitur_set | daftar_olah
        if len(daftar_mhs) == uji_utama and all(frozenset(hasil_proses) in uji_akhir
                                        for hasil_proses in combinations(daftar_mhs, uji_utama - 1)):
            daftar_set.add(daftar_mhs)
    fitur_proses = set()
    for daftar_akhir in daftar_set:
        kumpulan_temp = list(daftar_akhir)
        fitur_mhs = float(tabel_baru[kumpulan_temp].all(axis=1).mean())
        if fitur_mhs >= tabel_akhir:
            rekap_utama[daftar_akhir] = fitur_mhs
            fitur_proses.add(daftar_akhir)
    uji_akhir = fitur_proses
    uji_utama += 1

skor_temp = []
for skor_inti, data_mhs in rekap_utama.items():
    if len(skor_inti) == 1:
        continue
    for nilai_baru in range(1, len(skor_inti)):
        for daftar_final in combinations(skor_inti, nilai_baru):
            nilai_proses = frozenset(daftar_final)
            angka_olah = skor_inti - nilai_proses
            berkas_proses = data_mhs / rekap_utama[nilai_proses]
            info_olah = berkas_proses / rekap_utama[angka_olah]
            skor_temp.append({"from": ",".join(sorted(nilai_proses)),
                          "to": ",".join(sorted(angka_olah)),
                          "support": data_mhs, "confidence": berkas_proses, "lift": info_olah})
skor_temp.sort(key=lambda entry: entry["lift"], reverse=True)

print("=== POLA PEMBELIAN DENGAN DATAFRAME ===")
print("Ringkasan matriks transaksi:", tabel_baru.shape)
print("Jumlah item sering:", sum(len(data_set) == 1 for data_set in rekap_utama))
print("Minimum support:", tabel_akhir)
print("Aturan yang terbentuk:", len(skor_temp))
for tabel_set in skor_temp[:6]:
    print(tabel_set["from"], "->", tabel_set["to"],
          "support", round(tabel_set["support"], 3),
          "confidence", round(tabel_set["confidence"], 3),
          "lift", round(tabel_set["lift"], 3))
print("Contoh transaksi pertama:", tabel_baru.columns[tabel_baru.iloc[0].to_numpy()].tolist())
