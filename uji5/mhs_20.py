import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

wine_df = load_breast_cancer(as_frame=True).frame
xs = wine_df.drop(columns="target")
label = wine_df["target"]
print("Jumlah data:", xs.shape[0])
print("Total atribut:", xs.shape[1])
unik, banyak = np.unique(label, return_counts=True)
for u, b in zip(unik, banyak):
    print("Sebaran label:", (u, b))
X_train, X_te, y_tr, y_te = train_test_split(
    xs, label, test_size=0.2, random_state=42
)

learner = LogisticRegression(max_iter=5000)
learner.fit(X_train, y_tr)
y_pred = learner.predict(X_te)

print(classification_report(y_te, y_pred))
