import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC

raw = load_breast_cancer()
data = pd.DataFrame(raw.data, columns=raw.feature_names)
data["label"] = raw.target
variabel = data.drop("label", axis=1)
outputs = data["label"]

print(f"Jumlah sampel: {variabel.shape[0]}")
print(f"Total atribut: {variabel.shape[1]}")
x_latih, fitur_uji, ytrain, test_y = train_test_split(variabel, outputs, train_size=0.8, shuffle=True, random_state=42)
skala = MinMaxScaler()
x_latih = skala.fit_transform(x_latih)
fitur_uji = skala.transform(fitur_uji)

model = SVC(kernel="linear", C=0.5).fit(x_latih, ytrain)
y_pred = model.predict(fitur_uji)
skor_cv = cross_val_score(model, variabel, outputs, cv=10)
print(f"Rata-rata skor CV: {skor_cv.mean()}")
