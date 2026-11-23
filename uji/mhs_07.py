# Student 07 - EDA and preparation of energy consumption records
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures

rng = np.random.default_rng(707)
samples = 170
energy = pd.DataFrame({
    "meter_id": np.arange(9000, 9000 + samples),
    "building_area": rng.uniform(40, 400, samples),
    "occupants": rng.integers(1, 25, samples),
    "daily_kwh": rng.gamma(5, 3, samples),
    "outside_temp": rng.normal(29, 3, samples),
    "building_kind": rng.choice(["Office", "Dormitory", "Laboratory"], samples)
})
energy.loc[rng.choice(samples, 8, replace=False), "daily_kwh"] = np.nan
energy.loc[rng.choice(samples, 6, replace=False), "outside_temp"] = np.nan

# Data overview and quality check
print("First observations:\n", energy.iloc[:6])
print("Size:", energy.shape)
print("Schema:\n", energy.dtypes)
print("Statistics:\n", energy.describe(include="all"))
print("Null report:\n", energy.isnull().sum())
print("Building categories:\n", energy["building_kind"].unique())

# Summarize energy use by building type
print(energy.groupby("building_kind").agg(
    avg_energy=("daily_kwh", "mean"),
    avg_area=("building_area", "mean"),
    total_occupants=("occupants", "sum")
))
print("Correlation coefficients:\n", energy.select_dtypes("number").corr())

# Replace missing numeric observations with the group median
energy = energy.drop_duplicates(subset="meter_id")
energy["daily_kwh"] = energy.groupby("building_kind")["daily_kwh"].transform(
    lambda group: group.fillna(group.median())
)
energy["outside_temp"] = energy["outside_temp"].fillna(
    energy["outside_temp"].median()
)

# Use logarithm for highly skewed energy consumption
energy["daily_kwh_log"] = np.log1p(energy["daily_kwh"])

# Create a feature representing energy use per square meter
energy["kwh_per_area"] = energy["daily_kwh"] / energy["building_area"]

# Encode building category and generate interaction features
energy = pd.get_dummies(energy, columns=["building_kind"], dtype=int)
poly = PolynomialFeatures(degree=2, interaction_only=True, include_bias=False)
base_columns = ["building_area", "occupants", "outside_temp"]
expanded = poly.fit_transform(energy[base_columns])
expanded_names = poly.get_feature_names_out(base_columns)
expanded_frame = pd.DataFrame(expanded, columns=expanded_names, index=energy.index)
energy = pd.concat([energy.drop(columns=base_columns), expanded_frame], axis=1)

# Partition the target from the explanatory columns
target = energy["daily_kwh_log"]
features = energy.drop(columns=["daily_kwh_log", "daily_kwh", "meter_id"])
train_x, test_x, train_y, test_y = train_test_split(
    features, target, test_size=0.2, random_state=707
)

energy.to_csv("energy_eda_prepared.csv", index=False)
print("Final data size:", energy.shape)
print("Null values:", energy.isna().sum().sum())
print("Train rows:", train_x.shape[0])
print("Test rows:", test_x.shape[0])
