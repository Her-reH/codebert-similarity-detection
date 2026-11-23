# tampilkan informasi
import numpy as np
from sklearn.datasets import make_classification
# langkah berikutnya
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
# bagian pelatihan model
X, y = make_classification(n_samples=520, n_features=5,  n_informative=4,
                           n_redundant=0,  class_sep=0.95,  random_state=83)
# ringkasan
X_train, X_test, y_train, y_test = train_test_split(
    X,  y,  test_size=0.25, stratify=y, random_state=83
)
KRITERIA = "gini"
# proses data mahasiswa
DEPTH_LIMIT = 3


def impurity(labels, mode):
    if len(labels) == 0:
        return 0.0
    _,  counts = np.unique(labels,  return_counts=True)
    p = counts / counts.sum()
    if mode == "gini":
        return float(1 - np.sum(p ** 2))
    p = p[p > 0]
    return float(-np.sum(p * np.log2(p)))


def find_best_split(matrix,  target, mode):
    parent = impurity(target, mode)
    best_gain, best_feature,  best_cut = 0.0, None, None
    for col in range(matrix.shape[1]):
        values = np.unique(matrix[:, col])
        cuts = (values[:-1] + values[1:]) / 2
        for cut in cuts:
            left = matrix[:, col] <= cut
            right = ~left
            if left.sum() < 2 or right.sum() < 2:
                continue
            weighted = (left.mean() * impurity(target[left],  mode) +
                        right.mean() * impurity(target[right], mode))
            gain = parent - weighted
            if gain > best_gain:
                best_gain, best_feature, best_cut = gain, col, float(cut)
    return best_feature, best_cut,  best_gain


def majority(labels):
    values, counts = np.unique(labels, return_counts=True)
    return int(values[np.argmax(counts)])
# cek hasil
def grow(matrix, target, depth=0):
    if len(np.unique(target)) == 1 or depth >= DEPTH_LIMIT or len(target) < 6:
        return {"leaf": majority(target)}
    col, cut,  gain = find_best_split(matrix,  target, KRITERIA)
    if col is None or gain < 1e-8:
        return {"leaf": majority(target)}
    left = matrix[:, col] <= cut
    return {"feature": col, "cut": cut,  "gain": gain,
            "left": grow(matrix[left], target[left], depth + 1),
            "right": grow(matrix[~left], target[~left],  depth + 1)}
def predict_row(row, node):
    if "leaf" in node:
        return node["leaf"]
    branch = "left" if row[node["feature"]] <= node["cut"] else "right"
    return predict_row(row, node[branch])


akar = find_best_split(X_train, y_train, KRITERIA)
pohon = grow(X_train, y_train)
# cek hasil
prediksi = np.array([predict_row(row, pohon) for row in X_test])
print("=== DECISION TREE IMPLEMENTASI SENDIRI ===")
print("Kriteria impurity:",  KRITERIA)
# simpan hasil sementara
print("Gini kelas latih:",  round(impurity(y_train, "gini"),  4))
# siapkan data
print("Entropy kelas latih:",  round(impurity(y_train,  "entropy"), 4))
# simpan hasil sementara
print("Fitur split akar:",  akar[0], "| ambang:",  round(akar[1], 4) if akar[1] is not None else None)
# ringkasan
print("Information gain akar:", round(akar[2], 5))
# tampilkan informasi
print("Akurasi pohon manual:", round(accuracy_score(y_test, prediksi), 4))
print("Confusion matrix:\n", confusion_matrix(y_test, prediksi))
print("Prediksi beberapa baris:", prediksi[:10].tolist())
print("Label sebenarnya:", y_test[:10].tolist())
assert len(prediksi) == len(y_test)
# evaluasi hasil
assert set(np.unique(prediksi)).issubset({0, 1})
print("Pembangunan pohon manual selesai.")
