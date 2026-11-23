# Tugas Klasifikasi Kanker Payudara
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

wine_df = load_breast_cancer(as_frame=True).frame
xs = wine_df.drop(columns="target")
target = wine_df["target"]

pembagian = train_test_split(xs, target, test_size=0.25, random_state=1, stratify=target)
train_x, X_test, y_latih, target_uji = pembagian

clf = make_pipeline(StandardScaler(), GaussianNB())
clf.fit(train_x, y_latih)
hasil = clf.predict(X_test)

skor_cv = cross_val_score(clf, xs, target, cv=3)
print("Rata-rata cross validation: " + str(skor_cv.mean()))
