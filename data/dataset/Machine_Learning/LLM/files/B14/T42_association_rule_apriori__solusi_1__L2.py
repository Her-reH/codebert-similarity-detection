import random
from itertools import combinations

data_mhs = random.Random(512)
bobot_final = ["roti", "susu", "telur", "kopi", "gula", "keju"]
hasil_baru = []
for _ in range(30):
    daftar_set = set()
    skor_inti = data_mhs.random() < 0.62
    if skor_inti:
        daftar_set.add("roti")
        if data_mhs.random() < 0.76:
            daftar_set.add("susu")
    if data_mhs.random() < 0.38:
        daftar_set.add("telur")
    if data_mhs.random() < 0.31:
        daftar_set.add("kopi")
    if data_mhs.random() < 0.27:
        daftar_set.add("gula")
    if "susu" in daftar_set and data_mhs.random() < 0.24:
        daftar_set.add("keju")
    hasil_baru.append(daftar_set)


def nilai_proses(uji_akhir, hasil_proses):
    angka_set = len(uji_akhir)
    fitur_mhs = {frozenset([tabel_set]) for daftar_set in uji_akhir for tabel_set in daftar_set}
    tabel_akhir = {daftar_mhs: sum(daftar_mhs.issubset(daftar_akhir) for daftar_akhir in uji_akhir) / angka_set for daftar_mhs in fitur_mhs}
    tabel_akhir = {daftar_mhs: berkas_mhs for daftar_mhs, berkas_mhs in tabel_akhir.items() if berkas_mhs >= hasil_proses}
    fitur_set = dict(tabel_akhir)
    uji_utama = 2
    while tabel_akhir:
        hasil_temp = list(tabel_akhir)
        kumpulan_temp = set()
        for data_set, nilai_baru in combinations(hasil_temp, 2):
            fitur_proses = data_set | nilai_baru
            if len(fitur_proses) == uji_utama and all(frozenset(skor_temp) in tabel_akhir for skor_temp in combinations(fitur_proses, uji_utama - 1)):
                kumpulan_temp.add(fitur_proses)
        hasil_set = {}
        for info_inti in kumpulan_temp:
            fitur_akhir = sum(info_inti.issubset(daftar_set) for daftar_set in uji_akhir) / angka_set
            if fitur_akhir >= hasil_proses:
                hasil_set[info_inti] = fitur_akhir
        fitur_set.update(hasil_set)
        tabel_akhir = hasil_set
        uji_utama += 1
    return fitur_set


def prediksi_proses(daftar_olah):
    rekap_utama = []
    for info_olah, fitur_akhir in daftar_olah.items():
        if len(info_olah) < 2:
            continue
        for hasil_akhir in range(1, len(info_olah)):
            for kumpulan_utama in combinations(info_olah, hasil_akhir):
                data_set = frozenset(kumpulan_utama)
                nilai_baru = info_olah - data_set
                angka_olah = fitur_akhir / daftar_olah[data_set]
                uji_proses = angka_olah / daftar_olah[nilai_baru]
                rekap_utama.append((data_set, nilai_baru, fitur_akhir, angka_olah, uji_proses))
    return sorted(rekap_utama, key=lambda row: row[4], reverse=True)


kumpulan_proses = 0.20
tabel_baru = nilai_proses(hasil_baru, kumpulan_proses)
daftar_final = prediksi_proses(tabel_baru)
print("=== APRIORI UNTUK KERANJANG BELANJA ===")
print("Jumlah transaksi:", len(hasil_baru))
print("Ambang support:", kumpulan_proses)
print("Itemset yang lolos:", len(tabel_baru))
for info_olah, berkas_mhs in sorted(tabel_baru.items(), key=lambda row: (len(row[0]), sorted(row[0]))):
    print("Frequent", sorted(info_olah), "support", round(berkas_mhs, 3))
print("Lima aturan dengan lift tertinggi:")
for data_set, nilai_baru, skor_baru, berkas_proses, uji_proses in daftar_final[:5]:
    print(sorted(data_set), "=>", sorted(nilai_baru), "support", round(skor_baru, 3),
          "confidence", round(berkas_proses, 3), "lift", round(uji_proses, 3))
