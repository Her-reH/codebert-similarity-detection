import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

susun_01, susun_24 = make_classification(n_samples=620, n_features=9, n_informative=6,
                           n_redundant=2, class_sep=0.92, random_state=643)
susun_03, susun_02, susun_26, susun_25 = train_test_split(
    susun_01, susun_24, test_size=0.24, stratify=susun_24, random_state=643)
susun_17 = StandardScaler()
susun_03 = susun_17.fit_transform(susun_03)
susun_02 = susun_17.transform(susun_02)
susun_11 = susun_03.mean(axis=0)
susun_04 = susun_03 - susun_11
susun_06 = np.cov(susun_04, rowvar=False)
susun_07, susun_08 = np.linalg.eigh(susun_06)
susun_15 = np.argsort(susun_07)[::-1]
susun_07 = susun_07[susun_15]
susun_08 = susun_08[:, susun_15]
susun_23 = susun_07 / susun_07.sum()
susun_05 = susun_08[:, :4]
susun_10 = susun_04 @ susun_05
susun_09 = (susun_02 - susun_11) @ susun_05
susun_16 = PCA(n_components=4)
susun_22 = susun_16.fit_transform(susun_03)
susun_21 = susun_16.transform(susun_02)
susun_12 = LogisticRegression(max_iter=1200, C=0.8)
susun_13 = LogisticRegression(max_iter=1200, C=0.8)
susun_14 = LogisticRegression(max_iter=1200, C=0.8)
susun_12.fit(susun_03, susun_26)
susun_13.fit(susun_10, susun_26)
susun_14.fit(susun_22, susun_26)
susun_18 = accuracy_score(susun_25, susun_12.predict(susun_02))
susun_19 = accuracy_score(susun_25, susun_13.predict(susun_09))
susun_20 = accuracy_score(susun_25, susun_14.predict(susun_21))
print('=== PERBANDINGAN PROYEKSI KOMPONEN UTAMA ===')
print('Bentuk matriks awal:', susun_03.shape)
print('Eigenvalue terurut:', np.round(susun_07, 4).tolist())
print('Rasio varians kumulatif manual:', np.round(np.cumsum(susun_23), 4).tolist())
print('Rasio varians PCA sklearn:', np.round(susun_16.explained_variance_ratio_, 4).tolist())
print('Dimensi sesudah reduksi:', susun_10.shape[1])
print('Akurasi tanpa PCA:', round(susun_18, 4))
print('Akurasi setelah PCA manual:', round(susun_19, 4))
print('Akurasi setelah PCA sklearn:', round(susun_20, 4))
print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
print('Varians yang dipertahankan manual:', round(float(susun_23[:4].sum()), 4))
assert np.all(np.diff(susun_07) <= 1e-8)
assert np.isfinite(susun_09).all()
print('Eksperimen reduksi dimensi selesai.')
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
