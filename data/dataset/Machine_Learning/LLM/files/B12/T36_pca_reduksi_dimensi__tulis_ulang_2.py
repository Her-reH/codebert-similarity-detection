import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def susun_09():
    susun_01, susun_25 = make_classification(n_samples=710, n_features=9, n_informative=6,
                               n_redundant=2, class_sep=1.08, random_state=683)
    susun_03, susun_02, susun_27, susun_26 = train_test_split(
        susun_01, susun_25, test_size=0.22, stratify=susun_25, random_state=683)
    susun_18 = StandardScaler()
    susun_03 = susun_18.fit_transform(susun_03)
    susun_02 = susun_18.transform(susun_02)
    susun_12 = susun_03.mean(axis=0)
    susun_04 = susun_03 - susun_12
    susun_06 = np.cov(susun_04, rowvar=False)
    susun_07, susun_08 = np.linalg.eigh(susun_06)
    susun_16 = np.argsort(susun_07)[::-1]
    susun_07 = susun_07[susun_16]
    susun_08 = susun_08[:, susun_16]
    susun_24 = susun_07 / susun_07.sum()
    susun_05 = susun_08[:, :5]
    susun_11 = susun_04 @ susun_05
    susun_10 = (susun_02 - susun_12) @ susun_05
    susun_17 = PCA(n_components=5)
    susun_23 = susun_17.fit_transform(susun_03)
    susun_22 = susun_17.transform(susun_02)
    susun_13 = LogisticRegression(max_iter=1200, C=1.2)
    susun_14 = LogisticRegression(max_iter=1200, C=1.2)
    susun_15 = LogisticRegression(max_iter=1200, C=1.2)
    susun_13.fit(susun_03, susun_27)
    susun_14.fit(susun_11, susun_27)
    susun_15.fit(susun_23, susun_27)
    susun_19 = accuracy_score(susun_26, susun_13.predict(susun_02))
    susun_20 = accuracy_score(susun_26, susun_14.predict(susun_10))
    susun_21 = accuracy_score(susun_26, susun_15.predict(susun_22))
    print('=== PERBANDINGAN PROYEKSI KOMPONEN UTAMA ===')
    print('Bentuk matriks awal:', susun_03.shape)
    print('Eigenvalue terurut:', np.round(susun_07, 4).tolist())
    print('Rasio varians kumulatif manual:', np.round(np.cumsum(susun_24), 4).tolist())
    print('Rasio varians PCA sklearn:', np.round(susun_17.explained_variance_ratio_, 4).tolist())
    print('Dimensi sesudah reduksi:', susun_11.shape[1])
    print('Akurasi tanpa PCA:', round(susun_19, 4))
    print('Akurasi setelah PCA manual:', round(susun_20, 4))
    print('Akurasi setelah PCA sklearn:', round(susun_21, 4))
    print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
    print('Varians yang dipertahankan manual:', round(float(susun_24[:5].sum()), 4))
    assert np.all(np.diff(susun_07) <= 1e-8)
    assert np.isfinite(susun_10).all()
    print('Eksperimen reduksi dimensi selesai.')

if __name__ == "__main__":
    susun_09()
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
# Penamaan dan susunan ekspresi disesuaikan; proses inti tetap sama.
