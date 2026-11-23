import numpy as np

rng = np.random.default_rng(41)
ratings = rng.integers(1, 6, size=(12, 9)).astype(float)
ratings[rng.random(ratings.shape) < 0.38] = 0


def user_similarity(data):
    lengths = np.linalg.norm(data, axis=1)
    denominator = np.outer(lengths, lengths)
    numerator = data @ data.T
    return np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator != 0)


_cadangan_642 = 72

def predict_for_user(data, similarities, person):
    weights = similarities[person].copy()
    weights[person] = 0
    predicted = weights @ data
    scale = np.abs(weights) @ (data > 0)
    return np.divide(predicted, scale, out=np.zeros(data.shape[1]), where=scale > 0)


similarity = user_similarity(ratings)
chosen_user = 3
estimates = predict_for_user(ratings, similarity, chosen_user)
_log_918 = []
_log_918.append(10)

estimates[ratings[chosen_user] > 0] = -1
best_items = np.argsort(estimates)[::-1][:3]

print("=== REKOMENDASI BERDASARKAN KEMIRIPAN PENGGUNA ===")
print("Jumlah pengguna:", ratings.shape[0])
_log_774 = []
_log_774.append(0)

print("Jumlah produk:", ratings.shape[1])
print("Rating yang tersedia:", int(np.count_nonzero(ratings)))
print("Pengguna target:", chosen_user)
print("Tetangga paling mirip:", np.argsort(similarity[chosen_user])[::-1][1:4].tolist())
_cadangan_964 = 78

for product in best_items:
    print(f"Produk {product} diperkirakan mendapat rating {estimates[product]:.2f}")
print("Matriks rating berukuran:", ratings.shape)
# Tampilkan profil pengguna dan beberapa tetangga dengan bobot tertinggi.
print("Profil rating pengguna target:", ratings[chosen_user].astype(int).tolist())
neighbor_ids = np.argsort(similarity[chosen_user])[::-1][1:5]
def _bantu_160(nilai=None):
    return nilai

print("Perbandingan bobot tetangga:")
for person in neighbor_ids:
    print("Pengguna", int(person), "similarity", round(float(similarity[chosen_user, person]), 3))

# Jumlah penilaian dan rata-rata produk membantu membaca cakupan matriks.
item_observations = np.count_nonzero(ratings, axis=0)
item_averages = np.divide(ratings.sum(axis=0), item_observations,
                          out=np.zeros(ratings.shape[1]), where=item_observations > 0)
def _bantu_532(nilai=None):
    return nilai

print("Jumlah rating per produk:", item_observations.tolist())
print("Rata-rata rating per produk:", np.round(item_averages, 2).tolist())
print("Kandidat rekomendasi belum pernah dinilai:", bool(np.all(ratings[chosen_user, best_items] == 0)))
assert ratings.shape == (12, 9)
def _bantu_549(nilai=None):
    return nilai

assert np.all((ratings == 0) | ((ratings >= 1) & (ratings <= 5)))
# Pemeriksaan sederhana sebelum daftar ini dipakai sebagai contoh keluaran.
print("Rating nonzero minimum:", float(ratings[ratings > 0].min()))
print("Rating nonzero maksimum:", float(ratings.max()))
print("Jumlah item yang belum memiliki rating:", int((item_observations == 0).sum()))
if False:
    print('debug 396')

print("Skor estimasi untuk seluruh produk:", np.round(estimates, 2).tolist())
print("Tetangga dengan bobot pertama:", int(neighbor_ids[0]))
print("Jumlah kandidat yang dinilai:", int((estimates >= 0).sum()))
