import numpy as np
import pandas as pd
from itertools import combinations

angka = np.random.default_rng(824)
jenis = ["beras", "ayam", "cabai", "minyak", "teh", "biskuit", "kopi"]
rekap = []
for nomor in range(34):
    baris = angka.random(len(jenis)) < np.array([0.58, 0.44, 0.30, 0.51, 0.36, 0.33, 0.28])
    if baris[0] and angka.random() < 0.70:
        baris[3] = True
    if baris[4] and angka.random() < 0.42:
        baris[5] = True
    rekap.append(baris)

transaksi = pd.DataFrame(rekap, columns=jenis,
                         index=[f"TR{j:03d}" for j in range(len(rekap))])
batas_support = 0.18
support_data = {}
aktif = {frozenset([nama]) for nama in transaksi.columns
         if float(transaksi[nama].mean()) >= batas_support}
for bagian in aktif:
    support_data[bagian] = float(transaksi[next(iter(bagian))].mean())

ukuran = 2
while aktif:
    calon_gabungan = set()
    for satu, dua in combinations(aktif, 2):
        gabungan = satu.union(dua)
        if len(gabungan) == ukuran and all(frozenset(sub) in aktif
                                            for sub in combinations(gabungan, ukuran - 1)):
            calon_gabungan.add(gabungan)
    tahap_berikut = set()
    for gabungan in calon_gabungan:
        kolom = list(gabungan)
        support = float(transaksi[kolom].all(axis="columns").mean())
        if support >= batas_support:
            support_data[gabungan] = support
            tahap_berikut.add(gabungan)
    aktif = tahap_berikut
    ukuran += 1

hasil_aturan = []
for kelompok, dukungan in support_data.items():
    if len(kelompok) < 2:
        continue
    for banyak in range(1, len(kelompok)):
        for potongan in combinations(kelompok, banyak):
            kiri = frozenset(potongan)
            kanan = kelompok - kiri
            keyakinan = dukungan / support_data[kiri]
            nilai_lift = keyakinan / support_data[kanan]
            hasil_aturan.append((kiri, kanan, dukungan, keyakinan, nilai_lift))
hasil_aturan.sort(key=lambda record: record[4], reverse=True)

print("=== RANGKUMAN ASOSIASI DARI TABEL TRANSAKSI ===")
print("Dimensi tabel:", transaksi.shape)
print("Batas minimum:", batas_support)
print("Jumlah itemset:", len(support_data))
for kiri, kanan, sup, yakin, lift in hasil_aturan[:6]:
    print(",".join(sorted(kiri)), "ke", ",".join(sorted(kanan)),
          "support", round(sup, 3), "confidence", round(yakin, 3), "lift", round(lift, 3))
print("Isi baris pertama:", transaksi.columns[transaksi.iloc[0].to_numpy()].tolist())
