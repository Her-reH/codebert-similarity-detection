import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def program():
    ds = load_breast_cancer()
    dframe = pd.DataFrame(ds.data, columns=ds.feature_names)
    dframe["kelas"] = ds.target
    x_data = dframe.drop("kelas", axis=1)
    kelas = dframe["kelas"]

    print("Total sampel: " + str(x_data.shape[0]))
    print("Total atribut: " + str(x_data.shape[1]))

    x_latih, xtest, ytrain, label_uji = train_test_split(
        x_data, kelas, test_size=0.3, random_state=7, stratify=kelas
    )

    algo = DecisionTreeClassifier(max_depth=8, random_state=0).fit(x_latih, ytrain)
    y_pred = algo.predict(xtest)

    print(classification_report(label_uji, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(label_uji, y_pred))
    skor_cv = cross_val_score(algo, x_data, kelas, cv=5)
    print("Rata-rata cross validation: " + str(skor_cv.mean()))


if __name__ == "__main__":
    program()
