from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.metrics import f1_score

iris = load_iris()
Xa, Xb, ya, yb = train_test_split(iris.data, iris.target, test_size=0.3, random_state=99)

grid = {
    "n_estimators": [25, 50, 100],
    "max_depth": [2, 4, None],
}
pencarian = GridSearchCV(RandomForestClassifier(random_state=99), grid, cv=4, scoring="f1_macro")
pencarian.fit(Xa, ya)

print("Parameter terbaik:", pencarian.best_params_)
print("Skor CV terbaik:", round(pencarian.best_score_, 4))

hutan = pencarian.best_estimator_
f1 = f1_score(yb, hutan.predict(Xb), average="macro")
print("F1 macro data uji:", round(f1, 4))

print("Kepentingan fitur:")
pasangan = zip(iris.feature_names, hutan.feature_importances_)
for nama, nilai in sorted(pasangan, key=lambda t: -t[1]):
    print(f"  {nama:20s} {'#' * int(nilai * 50)} {nilai:.3f}")
