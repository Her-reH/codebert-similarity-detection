import pandas as pd
from sklearn import datasets
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

raw = datasets.load_iris(as_frame=True)
df = raw.frame
df["species"] = df["target"].map(dict(enumerate(raw.target_names)))

print(df.head())
print(df.groupby("species").mean(numeric_only=True))
print("Cek nilai kosong:\n", df.isnull().sum())

fitur = df.drop(columns=["target", "species"])
label = df["species"]
xtr, xts, ytr, yts = train_test_split(fitur, label, test_size=0.3, stratify=label, random_state=7)

pohon = DecisionTreeClassifier(max_depth=3, criterion="entropy", random_state=7)
pohon.fit(xtr, ytr)
hasil_uji = pohon.predict(xts)

print("Confusion matrix")
print(confusion_matrix(yts, hasil_uji, labels=raw.target_names))
print(classification_report(yts, hasil_uji))

penting = pd.Series(pohon.feature_importances_, index=fitur.columns)
print("Fitur paling berpengaruh:")
print(penting.sort_values(ascending=False))
