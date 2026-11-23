# Tugas Klasifikasi Kanker Payudara
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

# Ambil dataset kanker
raw_df = load_breast_cancer(as_frame=True).frame
fitur = raw_df.drop(columns="target")
tgt = raw_df["target"]

# Informasi data
print("Jumlah data:", fitur.shape[0])
print("Total atribut:", fitur.shape[1])
unik, banyak = np.unique(tgt, return_counts=True)
for u, b in zip(unik, banyak):
    print("Sebaran label:", (u, b))

# Split data
X_tr, test_x, target_latih, test_y = train_test_split(
    fitur, tgt, test_size=0.2, random_state=42
)

# Training model
mdl = LogisticRegression(max_iter=5000)
mdl.fit(X_tr, target_latih)
output_pred = mdl.predict(test_x)

# Evaluasi model
print(classification_report(test_y, output_pred))
