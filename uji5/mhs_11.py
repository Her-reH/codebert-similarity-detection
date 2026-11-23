# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.metrics import precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

ds = load_breast_cancer()
x_data = ds.data
target = ds.target
X_train, xtest, label_latih, target_uji = train_test_split(
    x_data, target, test_size=0.3, random_state=2024
)

normalizer = StandardScaler()
X_train = normalizer.fit_transform(X_train)
xtest = normalizer.transform(xtest)
predictor = DecisionTreeClassifier(max_depth=6, random_state=1).fit(X_train, label_latih)
yp = predictor.predict(xtest)
print(f"Precision: {precision_score(target_uji, yp)}")
print(f"Recall: {recall_score(target_uji, yp)}")
print(f"F1: {f1_score(target_uji, yp)}")
