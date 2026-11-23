import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# Generate academic performance data
np.random.seed(42)
rows = 150
data = {
    "student_id": np.arange(1, rows + 1),
    "age": np.random.randint(18, 25, rows),
    "study_hours": np.random.normal(4, 1.5, rows),
    "attendance": np.random.uniform(60, 100, rows),
    "task_score": np.random.normal(75, 10, rows),
    "exam_score": np.random.normal(72, 12, rows),
    "class_code": np.random.choice(["A", "B", "C"], rows)
}
df = pd.DataFrame(data)

# Insert missing values and repeated records
for col in ["study_hours", "attendance", "task_score"]:
    positions = np.random.choice(df.index, 6, replace=False)
    df.loc[positions, col] = np.nan
df = pd.concat([df, df.iloc[[3, 8]]], ignore_index=True)

# Explore the dataset
print("STUDENT DATA PREVIEW")
print(df.head())
print("DATA SHAPE:", df.shape)
print("DATA TYPES")
print(df.dtypes)
print("DESCRIPTIVE STATISTICS")
print(df.describe(include="all"))
print("MISSING VALUES")
print(df.isna().sum())
print("DUPLICATE ROWS:", df.duplicated().sum())

# Explore numeric relationships and groups
print("CORRELATION MATRIX")
print(df.select_dtypes(include=np.number).corr())
print("CLASS DISTRIBUTION")
print(df["class_code"].value_counts())
print("AVERAGE SCORES BY CLASS")
print(df.groupby("class_code")[["task_score", "exam_score"]].mean())

# Clean duplicated rows and missing values
df = df.drop_duplicates().copy()
numeric_cols = ["age", "study_hours", "attendance", "task_score", "exam_score"]
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Detect and cap outliers with IQR
for col in numeric_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    df[col] = df[col].clip(low, high)

# Encode class labels and scale numeric attributes
df = pd.get_dummies(df, columns=["class_code"], dtype=int)
scaler = StandardScaler()
df[numeric_cols] = scaler.fit_transform(df[numeric_cols])

# Split features and target
X = df.drop(columns=["exam_score"])
y = df["exam_score"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Save processed data and show final information
df.to_csv("student_cleaned.csv", index=False)
print("TRAIN SHAPE:", X_train.shape)
print("TEST SHAPE:", X_test.shape)
print("REMAINING NULL VALUES:", df.isna().sum().sum())
print("DATA PROCESSING COMPLETED")
