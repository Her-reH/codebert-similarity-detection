# Student 03 - EDA for campus library activity
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

rng = np.random.default_rng(303)
n_records = 160
library = pd.DataFrame({
    "member_code": [f"M{i:03d}" for i in range(n_records)],
    "books_borrowed": rng.poisson(4, n_records),
    "visit_duration": rng.gamma(2.5, 35, n_records),
    "late_returns": rng.integers(0, 5, n_records),
    "reading_rating": rng.normal(3.7, 0.7, n_records),
    "membership_type": rng.choice(["Regular", "Premium", "Student"], n_records)
})
library.loc[rng.choice(n_records, 9, replace=False), "visit_duration"] = np.nan
library.loc[rng.choice(n_records, 7, replace=False), "reading_rating"] = np.nan

# Initial data profiling
print(library.head(7))
print("Rows and columns:", library.shape)
print(library.info())
print(library.describe(include="all"))
print("Null frequency:\n", library.isna().sum())
print("Membership counts:\n", library.membership_type.value_counts())

# Explore behavior by membership group
summary = library.groupby("membership_type").agg(
    average_books=("books_borrowed", "mean"),
    average_visit=("visit_duration", "mean"),
    average_rating=("reading_rating", "mean")
)
print(summary)
print("Numeric correlation:\n", library.select_dtypes("number").corr())

# Review outliers using percentile boundaries
metrics = ["books_borrowed", "visit_duration", "late_returns", "reading_rating"]
for metric in metrics:
    lower = library[metric].quantile(0.05)
    upper = library[metric].quantile(0.95)
    print(metric, "outside range:", ((library[metric] < lower) |
                                      (library[metric] > upper)).sum())

# Remove duplicate members and impute missing measurements
library = library.drop_duplicates(subset="member_code")
for metric in metrics:
    library[metric] = library[metric].fillna(library[metric].median())

# Normalize numerical measurements
normalizer = MinMaxScaler()
library[metrics] = normalizer.fit_transform(library[metrics])

# Convert membership type into dummy variables
library = pd.get_dummies(library, columns=["membership_type"], dtype=int)

# Define a simple reading activity label
library["active_reader"] = np.where(
    library["books_borrowed"] >= library["books_borrowed"].median(), 1, 0
)

# Prepare data for a later prediction task
target = library["reading_rating"]
features = library.drop(columns=["reading_rating", "member_code"])
x_train, x_test, y_train, y_test = train_test_split(
    features, target, test_size=0.25, random_state=303
)
library.to_csv("library_prepared.csv", index=False)
print("Prepared shape:", library.shape)
print("Training rows:", len(x_train))
print("Testing rows:", len(x_test))
print("Null cells remaining:", library.isna().sum().sum())

# Additional validation report for library usage
def build_quality_report(frame):
    report = {}
    report["record_count"] = int(len(frame))
    report["column_count"] = int(frame.shape[1])
    report["complete_rows"] = int(frame.notna().all(axis=1).sum())
    report["empty_cells"] = int(frame.isna().sum().sum())
    report["unique_members"] = int(frame["member_code"].nunique())
    return report

quality_report = build_quality_report(library if "library" in globals() else records)
print("QUALITY REPORT")
for label, value in quality_report.items():
    print(label, "=", value)
