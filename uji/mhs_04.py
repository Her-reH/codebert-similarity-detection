# Student 04 - Analysis and cleaning of library records
import pandas as pd
import numpy as np
from sklearn.preprocessing import RobustScaler
from sklearn.model_selection import train_test_split

randomizer = np.random.default_rng(404)
total = 160
rows = []
for idx in range(total):
    rows.append({
        "member_code": "M" + str(idx + 1).zfill(3),
        "books_borrowed": int(randomizer.poisson(4)),
        "visit_duration": float(randomizer.gamma(2.5, 35)),
        "late_returns": int(randomizer.integers(0, 5)),
        "reading_rating": float(randomizer.normal(3.7, 0.7)),
        "membership_type": str(randomizer.choice(["Regular", "Premium", "Student"]))
    })
records = pd.DataFrame(rows)
records.loc[randomizer.choice(total, 9, replace=False), "visit_duration"] = np.nan
records.loc[randomizer.choice(total, 7, replace=False), "reading_rating"] = np.nan

# Dataset overview
print("Preview:\n", records.sample(5, random_state=4))
print("Dimension:", records.shape)
print("Data types:\n", records.dtypes)
print("Statistics:\n", records.describe())
print("Missing data:\n", records.isnull().sum())
print("Category frequency:\n", records["membership_type"].value_counts())

# Group comparison and correlation
group_report = records.pivot_table(
    index="membership_type",
    values=["books_borrowed", "visit_duration", "reading_rating"],
    aggfunc="median"
)
print("Group report:\n", group_report)
print("Correlation:\n", records.select_dtypes(include="number").corr(method="spearman"))

# Find extreme values with the interquartile range
check_fields = ["books_borrowed", "visit_duration", "late_returns", "reading_rating"]
for field in check_fields:
    first_quartile = records[field].quantile(0.25)
    third_quartile = records[field].quantile(0.75)
    width = third_quartile - first_quartile
    flags = (records[field] < first_quartile - 1.5 * width) | (
        records[field] > third_quartile + 1.5 * width
    )
    print("Potential outliers in", field, "=", flags.sum())

# Clean the table
records = records.drop_duplicates().reset_index(drop=True)
records[check_fields] = records[check_fields].apply(
    lambda series: series.fillna(series.median())
)

# Robust scaling and categorical encoding
robust_scaler = RobustScaler()
records[check_fields] = robust_scaler.fit_transform(records[check_fields])
records["membership_type"] = records["membership_type"].map({
    "Regular": 1, "Premium": 2, "Student": 3
})

# Create a boolean feature from borrowing activity
records["frequent_borrower"] = (
    records["books_borrowed"] > records["books_borrowed"].mean()
).astype(int)

# Split the target column from explanatory variables
labels = records.pop("reading_rating")
inputs = records.drop(columns=["member_code"])
train_part, test_part, train_labels, test_labels = train_test_split(
    inputs, labels, test_size=0.25, random_state=404
)

records.assign(reading_rating=labels).to_csv("library_clean_result.csv", index=False)
print("Output dimension:", records.shape)
print("Train/test:", train_part.shape, test_part.shape)
print("Missing values after processing:", records.isna().sum().sum())
print("Library preprocessing completed.")

# Additional validation report for library usage
def build_quality_report(frame):
    report = {}
    report["record_count"] = int(len(frame))
    report["column_count"] = int(frame.shape[1])
    report["complete_rows"] = int(frame.notna().all(axis=1).sum())
    report["empty_cells"] = int(frame.isna().sum().sum())
    report["unique_members"] = int(frame["member_code"].nunique())
    return report

quality_report = build_quality_report(records)
print("QUALITY REPORT")
for label, value in quality_report.items():
    print(label, "=", value)
