import numpy as np

np.random.seed(9)
pusat_asli = np.array([[2, 2], [8, 3], [5, 8]])
data = np.vstack([np.random.randn(60, 2) + c for c in pusat_asli])


def inisialisasi(data, k):
    indeks = np.random.choice(len(data), k, replace=False)
    return data[indeks].copy()


def tetapkan_cluster(data, pusat):
    jarak = np.linalg.norm(data[:, None, :] - pusat[None, :, :], axis=2)
    return jarak.argmin(axis=1)


def perbarui_pusat(data, label, k):
    return np.array([data[label == j].mean(axis=0) for j in range(k)])


k = 3
pusat = inisialisasi(data, k)
for iterasi in range(100):
    label = tetapkan_cluster(data, pusat)
    pusat_baru = perbarui_pusat(data, label, k)
    if np.allclose(pusat, pusat_baru):
        print("Konvergen pada iterasi", iterasi + 1)
        break
    pusat = pusat_baru

print("Pusat cluster akhir:")
print(np.round(pusat, 2))
for j in range(k):
    print(f"Cluster {j}: {np.sum(label == j)} titik")
