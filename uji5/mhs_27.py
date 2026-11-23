# Tugas Klasifikasi Kanker Payudara
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from sklearn.datasets import load_breast_cancer


def utama():
    loaded = load_breast_cancer()
    dataset = pd.DataFrame(loaded.data, columns=loaded.feature_names)
    dataset["kelas"] = loaded.target
    inputs = dataset.drop("kelas", axis=1)
    ys = dataset["kelas"]

    print(f"Total sampel: {inputs.shape[0]}")
    print(f"Total atribut: {inputs.shape[1]}")

    xtrain, test_x, label_latih, target_uji = train_test_split(
        inputs, ys, test_size=0.3, random_state=7, stratify=ys
    )

    model = DecisionTreeClassifier(max_depth=8, random_state=0).fit(xtrain, label_latih)
    output_pred = model.predict(test_x)

    print(classification_report(target_uji, output_pred))
    print("Confusion matrix:")
    print(confusion_matrix(target_uji, output_pred))
    skor_cv = cross_val_score(model, inputs, ys, cv=5)
    print(f"Rata-rata cross validation: {skor_cv.mean()}")


if __name__ == "__main__":
    utama()
