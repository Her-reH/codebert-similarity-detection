import numpy as np
import pandas as pd

acak = np.random.default_rng(117)
isi = acak.integers(1, 6, size=(15, 11)).astype(float)
isi[acak.random(isi.shape) < 0.34] = 0
profil = pd.DataFrame(isi, index=[f"U{i:02d}" for i in range(15)],
                      columns=[f"B{i:02d}" for i in range(11)])

rata_user = profil.mask(profil.eq(0)).mean(axis=1).fillna(0)
selisih = profil.sub(rata_user, axis="index").mask(profil.eq(0), 0).to_numpy().T
panjang_kolom = np.sqrt((selisih * selisih).sum(axis=1))
penyebut = np.outer(panjang_kolom, panjang_kolom)
kemiripan_produk = np.divide(selisih @ selisih.T, penyebut,
                             out=np.zeros_like(penyebut), where=penyebut > 0)

akun_aktif = "U04"
rekam = profil.loc[akun_aktif].to_numpy()
jumlah_terbobot = rekam @ kemiripan_produk
skala = (rekam > 0).astype(float) @ np.abs(kemiripan_produk)
hasil_estimasi = np.divide(jumlah_terbobot, skala,
                           out=np.zeros_like(jumlah_terbobot), where=skala > 0)
hasil_estimasi[rekam > 0] = -np.inf
pilihan = np.argsort(-hasil_estimasi)

print("=== PERKIRAAN PILIHAN DENGAN KEMIRIPAN ITEM ===")
print("Ukuran data pengguna-produk:", profil.shape)
print("Akun aktif:", akun_aktif)
print("Saran produk teratas:")
for posisi in pilihan[:3]:
    print(profil.columns[posisi], "skor", round(float(hasil_estimasi[posisi]), 3))
print("Rerata rating yang tercatat:", round(float(profil.replace(0, np.nan).stack().mean()), 2))
print("Jumlah nilai kosong:", int((profil == 0).sum().sum()))
print("Rating milik akun pilihan:", rekam.tolist())
print("Jumlah pengulas per item:", (profil > 0).sum(axis=0).tolist())

# Tiga item yang paling dekat dengan item pertama dijadikan contoh kemiripan.
referensi_item = 0
item_sejenis = np.argsort(kemiripan_produk[referensi_item])[::-1][1:4]
for letak in item_sejenis:
    print("Kedekatan", profil.columns[referensi_item], "dengan",
          profil.columns[letak], round(float(kemiripan_produk[referensi_item, letak]), 3))

jumlah_sel = profil.shape[0] * profil.shape[1]
sel_berisi = int((profil > 0).to_numpy().sum())
print("Rasio rating terisi:", round(sel_berisi / jumlah_sel, 3))
print("Daftar lima kandidat:", [(profil.columns[i], round(float(hasil_estimasi[i]), 2)) for i in pilihan[:5]])
print("Jumlah kandidat yang belum dinilai:", int((rekam == 0).sum()))
assert profil.shape == (15, 11)
assert np.all(np.isfinite(kemiripan_produk))
print("Jumlah produk dengan setidaknya satu rating:", int((profil > 0).any(axis=0).sum()))
print("Rerata tiap akun:", np.round(profil.replace(0, np.nan).mean(axis=1).fillna(0).to_numpy(), 2).tolist())
print("Lima taksiran teratas:", np.round(hasil_estimasi[pilihan[:5]], 2).tolist())
print("Jumlah item yang bisa direkomendasikan:", int((rekam == 0).sum()))
print("Matriks kemiripan simetris:", bool(np.allclose(kemiripan_produk, kemiripan_produk.T)))
print("Item rata-rata tertinggi:", str(profil.replace(0, np.nan).mean().idxmax()))
print("Item paling banyak dinilai:", str((profil > 0).sum().idxmax()))
print("Nilai similarity maksimum:", round(float(kemiripan_produk.max()), 3))
print("Jumlah akun yang memiliki rating:", int((profil > 0).any(axis=1).sum()))
print("Bentuk array similarity:", kemiripan_produk.shape)
