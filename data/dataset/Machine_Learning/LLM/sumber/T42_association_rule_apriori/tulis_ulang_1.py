import random
from itertools import combinations

pengacak = random.Random(512)
produk = ["roti", "susu", "telur", "kopi", "gula", "keju"]
keranjang = []
for nomor in range(30):
    belanja = set()
    roti_ada = pengacak.random() < 0.62
    if roti_ada:
        belanja.update(["roti"])
        if pengacak.random() < 0.76:
            belanja.add("susu")
    for barang, peluang in [("telur", 0.38), ("kopi", 0.31), ("gula", 0.27)]:
        if pengacak.random() < peluang:
            belanja.add(barang)
    if "susu" in belanja and pengacak.random() < 0.24:
        belanja.add("keju")
    keranjang.append(belanja)


def cari_pola(data, batas):
    jumlah = len(data)
    kandidat_awal = {frozenset([x]) for row in data for x in row}
    lolos = {x: sum(x.issubset(row) for row in data) / jumlah for x in kandidat_awal}
    lolos = {x: s for x, s in lolos.items() if s >= batas}
    seluruh = dict(lolos)
    ukuran = 2
    while lolos:
        gabungan = set()
        for x, y in combinations(lolos, 2):
            calon = x | y
            if len(calon) == ukuran and all(frozenset(t) in lolos for t in combinations(calon, ukuran - 1)):
                gabungan.add(calon)
        tahap = {}
        for calon in gabungan:
            nilai = sum(calon <= row for row in data) / jumlah
            if nilai >= batas:
                tahap[calon] = nilai
        seluruh.update(tahap)
        lolos = tahap
        ukuran += 1
    return seluruh


def bentuk_aturan(pola):
    daftar = []
    for gabung, dukungan in pola.items():
        if len(gabung) == 1:
            continue
        for ukuran in range(1, len(gabung)):
            for sisi_kiri in combinations(gabung, ukuran):
                kiri = frozenset(sisi_kiri)
                kanan = gabung - kiri
                yakin = dukungan / pola[kiri]
                kekuatan = yakin / pola[kanan]
                daftar.append((kiri, kanan, dukungan, yakin, kekuatan))
    return sorted(daftar, key=lambda x: x[-1], reverse=True)


ambang = 0.20
pola_lolos = cari_pola(keranjang, ambang)
aturan = bentuk_aturan(pola_lolos)
print("=== HASIL POLA KERANJANG ===")
print("Total data belanja:", len(keranjang), "| item:", produk)
print("Ambang minimum support:", ambang)
print("Pola yang memenuhi:", len(pola_lolos))
for kiri, kanan, sup, conf, lift in aturan[:5]:
    print(sorted(kiri), "menuju", sorted(kanan), round(sup, 3), round(conf, 3), round(lift, 3))
print("Aturan terbentuk:", len(aturan))
