# Student 06: EDA on online shop orders
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PowerTransformer

seed_value = 606
rs = np.random.RandomState(seed_value)
order_count = 185

orders = pd.DataFrame({
    "order_ref": [f"ORD{x:04d}" for x in range(order_count)],
    "quantity": rs.randint(1, 9, order_count),
    "unit_price": rs.lognormal(3.2, 0.6, order_count),
    "delivery_days": rs.gamma(2.2, 2.0, order_count),
    "customer_age": rs.randint(18, 65, order_count),
    "review_score": rs.normal(4.0, 0.65, order_count),
    "payment_method": rs.choice(["Card", "Transfer", "E-wallet"], order_count)
})
orders.loc[rs.choice(order_count, 10, replace=False), "unit_price"] = np.nan
orders.loc[rs.choice(order_count, 8, replace=False), "delivery_days"] = np.nan

# Inspect table structure
print(orders.tail())
print("Dataset shape:", orders.shape)
print(orders.dtypes)
print(orders.describe(include="all"))
print("Missing cells:", orders.isna().sum())
print("Payment methods:\n", orders["payment_method"].value_counts())

# Explore sales patterns
orders["order_value"] = orders["quantity"] * orders["unit_price"]
print(orders.groupby("payment_method")["order_value"].agg(["mean", "sum"]))
print(orders.select_dtypes("number").corr())

# Examine skew and unusual values
for item in ["unit_price", "delivery_days", "order_value"]:
    print(item, "skewness:", orders[item].skew())

# Remove duplicate references and fill incomplete values
orders = orders.drop_duplicates(subset="order_ref")
for item in ["unit_price", "delivery_days", "review_score"]:
    orders[item] = orders[item].fillna(orders[item].median())
orders["order_value"] = orders["order_value"].fillna(
    orders["quantity"] * orders["unit_price"]
)

# Apply power transformation to skewed variables
power = PowerTransformer(method="yeo-johnson")
orders[["unit_price", "delivery_days", "order_value"]] = power.fit_transform(
    orders[["unit_price", "delivery_days", "order_value"]]
)

# Encode payment categories
orders = pd.get_dummies(orders, columns=["payment_method"], prefix="pay", dtype=int)

# Add a delivery performance flag
orders["delivery_on_time"] = (orders["delivery_days"] < 1.0).astype(int)

# Split data for a sample prediction target
y = orders["review_score"]
X = orders.drop(columns=["review_score", "order_ref"])
x_train, x_valid, y_train, y_valid = train_test_split(
    X, y, test_size=0.3, random_state=seed_value
)

orders.to_csv("orders_preprocessed.csv", index=False)
print("Null count after cleaning:", orders.isna().sum().sum())
print("Train size:", x_train.shape)
print("Validation size:", x_valid.shape)
print("Order preprocessing done.")
