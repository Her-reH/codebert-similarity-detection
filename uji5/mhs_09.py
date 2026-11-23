# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.svm import SVC


def run():
    df = load_breast_cancer(as_frame=True).frame
    data_x = df.drop(columns="target")
    target = df["target"]

    print("Banyak data:", data_x.shape[0])
    print("Fitur:", data_x.shape[1])

    fitur_latih, x_test, ytrain, y_test = train_test_split(
        data_x, target, test_size=0.33, random_state=42
    )

    std = MinMaxScaler()
    fitur_latih = std.fit_transform(fitur_latih)
    x_test = std.transform(x_test)

    pemodel = SVC(kernel="linear", C=2.0).fit(fitur_latih, ytrain)
    y_pred = pemodel.predict(x_test)

    print("Skor akurasi:", accuracy_score(y_test, y_pred))
    print("Precision:", precision_score(y_test, y_pred))
    print("Recall:", recall_score(y_test, y_pred))
    print("F1:", f1_score(y_test, y_pred))


if __name__ == "__main__":
    run()
