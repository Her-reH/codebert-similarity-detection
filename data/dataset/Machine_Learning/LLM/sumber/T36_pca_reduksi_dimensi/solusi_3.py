import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


class EksperimenKampus:
    def jalankan(self):
        X, y = make_classification(n_samples=560, n_features=9, n_informative=6,
                                   n_redundant=2, class_sep=1.0, random_state=727)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.27, stratify=y, random_state=727)
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        mean_vector = X_train.mean(axis=0)
        centered = X_train - mean_vector
        covariance = np.cov(centered, rowvar=False)
        eigenvalue, eigenvector = np.linalg.eigh(covariance)
        order = np.argsort(eigenvalue)[::-1]
        eigenvalue = eigenvalue[order]
        eigenvector = eigenvector[:, order]
        variance_ratio = eigenvalue / eigenvalue.sum()
        components = eigenvector[:, :3]
        manual_train = centered @ components
        manual_test = (X_test - mean_vector) @ components
        pca = PCA(n_components=3)
        sk_train = pca.fit_transform(X_train)
        sk_test = pca.transform(X_test)
        model_full = LogisticRegression(max_iter=1200, C=0.65)
        model_manual = LogisticRegression(max_iter=1200, C=0.65)
        model_sklearn = LogisticRegression(max_iter=1200, C=0.65)
        model_full.fit(X_train, y_train)
        model_manual.fit(manual_train, y_train)
        model_sklearn.fit(sk_train, y_train)
        score_full = accuracy_score(y_test, model_full.predict(X_test))
        score_manual = accuracy_score(y_test, model_manual.predict(manual_test))
        score_pca = accuracy_score(y_test, model_sklearn.predict(sk_test))
        print('=== PCA EIGEN DAN SCIKIT-LEARN ===')
        print('Bentuk matriks awal:', X_train.shape)
        print('Eigenvalue terurut:', np.round(eigenvalue, 4).tolist())
        print('Rasio varians kumulatif manual:', np.round(np.cumsum(variance_ratio), 4).tolist())
        print('Rasio varians PCA sklearn:', np.round(pca.explained_variance_ratio_, 4).tolist())
        print('Dimensi sesudah reduksi:', manual_train.shape[1])
        print('Akurasi tanpa PCA:', round(score_full, 4))
        print('Akurasi setelah PCA manual:', round(score_manual, 4))
        print('Akurasi setelah PCA sklearn:', round(score_pca, 4))
        print('Selisih proyeksi nilai singular tidak dibandingkan karena arah eigen dapat berbeda tanda.')
        print('Varians yang dipertahankan manual:', round(float(variance_ratio[:3].sum()), 4))
        assert np.all(np.diff(eigenvalue) <= 1e-8)
        assert np.isfinite(manual_test).all()
        print('Eksperimen reduksi dimensi selesai.')

if __name__ == "__main__":
    EksperimenKampus().jalankan()
# Kovarians dihitung setelah fitur distandardisasi.
# Eigenvector dengan eigenvalue terbesar dipakai sebagai arah komponen utama.
# Akurasi diukur pada partisi uji yang tidak digunakan untuk fitting scaler.
# Kovarians dihitung setelah fitur distandardisasi.
