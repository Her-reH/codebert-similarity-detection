import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (confusion_matrix, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, accuracy_score)


class EksperimenKampus:
    def jalankan(self):
        X, y = make_classification(n_samples=610, n_features=7, n_informative=5,
                                   n_redundant=1, class_sep=1.0, flip_y=0.045,
                                   random_state=409)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.27, random_state=409, stratify=y
        )
        normalisasi = StandardScaler()
        X_train = normalisasi.fit_transform(X_train)
        X_test = normalisasi.transform(X_test)
        model = LogisticRegression(C=0.65, max_iter=1200)
        model.fit(X_train, y_train)
        score = model.predict_proba(X_test)[:, 1]
        prediksi = (score >= 0.5).astype(int)

        def hitung_manual(aktual, tebakan):
            tp = int(np.sum((aktual == 1) & (tebakan == 1)))
            tn = int(np.sum((aktual == 0) & (tebakan == 0)))
            fp = int(np.sum((aktual == 0) & (tebakan == 1)))
            fn = int(np.sum((aktual == 1) & (tebakan == 0)))
            presisi = tp / (tp + fp) if tp + fp else 0.0
            sensitivitas = tp / (tp + fn) if tp + fn else 0.0
            f1 = 2 * presisi * sensitivitas / (presisi + sensitivitas) if presisi + sensitivitas else 0.0
            return np.array([[tn, fp], [fn, tp]]), presisi, sensitivitas, f1

        def auc_dari_skor(aktual, probabilitas):
            ambang = np.r_[np.inf, np.sort(np.unique(probabilitas))[::-1], -np.inf]
            fpr, tpr = [], []
            positif = max(1, int(np.sum(aktual == 1)))
            negatif = max(1, int(np.sum(aktual == 0)))
            for batas in ambang:
                tebak = probabilitas >= batas
                fpr.append(np.sum(tebak & (aktual == 0)) / negatif)
                tpr.append(np.sum(tebak & (aktual == 1)) / positif)
            luas = sum((fpr[i] - fpr[i - 1]) * (tpr[i] + tpr[i - 1]) / 2
                        for i in range(1, len(fpr)))
            return float(luas), np.asarray(fpr), np.asarray(tpr)

        matriks, presisi, recall, f1 = hitung_manual(y_test, prediksi)
        auc_manual, fpr_manual, tpr_manual = auc_dari_skor(y_test.to_numpy() if hasattr(y_test, "to_numpy") else y_test, score)
        print("=== PERHITUNGAN METRIK EVALUASI SECARA MANUAL ===")
        print("Akurasi:", round(accuracy_score(y_test, prediksi), 4))
        print("Confusion matrix manual:\n", matriks)
        print("Confusion matrix sklearn:\n", confusion_matrix(y_test, prediksi))
        print("Precision manual / sklearn:", round(presisi, 4), round(precision_score(y_test, prediksi, zero_division=0), 4))
        print("Recall manual / sklearn:", round(recall, 4), round(recall_score(y_test, prediksi, zero_division=0), 4))
        print("F1 manual / sklearn:", round(f1, 4), round(f1_score(y_test, prediksi, zero_division=0), 4))
        print("AUC manual / sklearn:", round(auc_manual, 4), round(roc_auc_score(y_test, score), 4))
        fpr_sklearn, tpr_sklearn, _ = roc_curve(y_test, score)
        print("Jumlah titik ROC manual:", len(fpr_manual))
        print("Jumlah titik ROC sklearn:", len(fpr_sklearn))
        assert np.allclose(matriks, confusion_matrix(y_test, prediksi))
        assert abs(auc_manual - roc_auc_score(y_test, score)) < 1e-6
        print("Pencocokan metrik manual selesai.")

if __name__ == "__main__":
    EksperimenKampus().jalankan()
