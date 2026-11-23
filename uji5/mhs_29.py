# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

df = load_breast_cancer(as_frame=True).frame
data_x = df.drop(columns="target")
ys = df["target"]

pembagian = train_test_split(data_x, ys, test_size=0.25, random_state=1, stratify=ys)
x_train, fitur_uji, train_y, y_test = pembagian

estimator = make_pipeline(StandardScaler(), DecisionTreeClassifier(max_depth=3, random_state=0))
estimator.fit(x_train, train_y)
y_pred = estimator.predict(fitur_uji)

print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))
