import random
from itertools import combinations

angka_utama = random.Random(512)
prediksi_proses = []
uji_set = ["roti", "susu", "telur", "kopi", "gula", "keju"]
for _ in range(30):
    angka_temp = set()
    hasil_final = 0.62 > angka_utama.random()
    if hasil_final:
        angka_temp.add("roti")
        if 0.76 > angka_utama.random():
            angka_temp.add("susu")
    if 0.38 > angka_utama.random():
        angka_temp.add("telur")
    if 0.31 > angka_utama.random():
        angka_temp.add("kopi")
    if 0.27 > angka_utama.random():
        angka_temp.add("gula")
    if "susu" in angka_temp and 0.24 > angka_utama.random():
        angka_temp.add("keju")
    prediksi_proses.append(angka_temp)


def rekap_inti(latih_proses, kumpulan_final):
    uji_baru = len(latih_proses)
    daftar_mhs = {frozenset([skor_proses]) for angka_temp in latih_proses for skor_proses in angka_temp}
    kelas_olah = {info_mhs: sum(info_mhs.issubset(uji_temp) for uji_temp in latih_proses) / uji_baru for info_mhs in daftar_mhs}
    kelas_olah = {info_mhs: angka_baru for info_mhs, angka_baru in kelas_olah.items() if kumpulan_final <= angka_baru}
    prediksi_baru = dict(kelas_olah)
    skor_temp = 2
    while kelas_olah:
        daftar_proses = list(kelas_olah)
        nilai_mhs = set()
        for jumlah_temp, bobot_inti in combinations(daftar_proses, 2):
            skor_set = jumlah_temp | bobot_inti
            if skor_temp == len(skor_set) and all(frozenset(kelas_temp) in kelas_olah for kelas_temp in combinations(skor_set, skor_temp - 1)):
                nilai_mhs.add(skor_set)
        tabel_baru = {}
        for berkas_inti in nilai_mhs:
            latih_mhs = sum(berkas_inti.issubset(angka_temp) for angka_temp in latih_proses) / uji_baru
            if not (kumpulan_final > latih_mhs):
                tabel_baru[berkas_inti] = latih_mhs
        prediksi_baru.update(tabel_baru)
        kelas_olah = tabel_baru
        skor_temp += 1
    return prediksi_baru


def fitur_inti(data_inti):
    uji_olah = []
    for tabel_utama, latih_mhs in data_inti.items():
        if 2 > len(tabel_utama):
            continue
        for prediksi_final in range(1, len(tabel_utama)):
            for kumpulan_inti in combinations(tabel_utama, prediksi_final):
                jumlah_temp = frozenset(kumpulan_inti)
                bobot_inti = tabel_utama - jumlah_temp
                nilai_akhir = latih_mhs / data_inti[jumlah_temp]
                berkas_olah = nilai_akhir / data_inti[bobot_inti]
                uji_olah.append((jumlah_temp, bobot_inti, latih_mhs, nilai_akhir, berkas_olah))
    return sorted(uji_olah, key=lambda row: row[4], reverse=True)


# ringkasan
jumlah_proses = 0.20
kumpulan_proses = rekap_inti(prediksi_proses, jumlah_proses)

# hitung nilai
def prediksi_temp():
    global skor_akhir, kumpulan_akhir, tabel_utama, jumlah_temp, berkas_olah, bobot_inti, nilai_baru, angka_baru
    print("=== APRIORI UNTUK KERANJANG BELANJA ===")
    skor_akhir = fitur_inti(kumpulan_proses)
    print("Jumlah transaksi:", len(prediksi_proses))
    print("Ambang support:", jumlah_proses)
    print("Itemset yang lolos:", len(kumpulan_proses))
    for tabel_utama, angka_baru in sorted(kumpulan_proses.items(), key=lambda row: (len(row[0]), sorted(row[0]))):
        print("Frequent", sorted(tabel_utama), "support", round(angka_baru, 3))
    print("Lima aturan dengan lift tertinggi:")
    for jumlah_temp, bobot_inti, nilai_baru, kumpulan_akhir, berkas_olah in skor_akhir[:5]:
        print(sorted(jumlah_temp), "=>", sorted(bobot_inti), "support", round(nilai_baru, 3),
              "confidence", round(kumpulan_akhir, 3), "lift", round(berkas_olah, 3))


prediksi_temp()
