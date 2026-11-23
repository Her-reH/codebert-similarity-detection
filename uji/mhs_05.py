"""Student 05: EDA and preprocessing for a small weather dataset."""
import pandas as pd
import numpy as np
from sklearn.preprocessing import QuantileTransformer
from sklearn.model_selection import train_test_split

def build_weather_data(size=175):
    gen = np.random.default_rng(505)
    return pd.DataFrame({
        "station": [f"W-{x:03d}" for x in range(size)],
        "temperature": gen.normal(28, 4, size),
        "humidity": gen.uniform(35, 95, size),
        "wind_speed": gen.weibull(2, size) * 12,
        "rainfall": gen.exponential(8, size),
        "weather_label": gen.choice(["Sunny", "Cloudy", "Rainy"], size)
    })

def show_profile(frame):
    print("Weather sample\n", frame.head())
    print("Shape:", frame.shape)
    print("Types:\n", frame.dtypes)
    print("Description:\n", frame.describe(include="all"))
    print("Null counts:\n", frame.isna().sum())
    print("Weather distribution:\n", frame.weather_label.value_counts())

def compare_conditions(frame):
    print(frame.groupby("weather_label")[
        ["temperature", "humidity", "rainfall"]
    ].agg(["mean", "median"]))
    print("Correlation:\n", frame.select_dtypes("number").corr())

def repair_data(frame):
    result = frame.copy()
    result.drop_duplicates(subset="station", inplace=True)
    numeric = result.select_dtypes(include="number").columns
    result[numeric] = result[numeric].apply(
        lambda col: col.fillna(col.median())
    )
    return result

weather = build_weather_data()
weather.loc[[4, 18, 29, 60], "humidity"] = np.nan
weather.loc[[7, 22, 45], "rainfall"] = np.nan
show_profile(weather)
compare_conditions(weather)

clean = repair_data(weather)
measurements = ["temperature", "humidity", "wind_speed", "rainfall"]
for name in measurements:
    low = clean[name].quantile(0.03)
    high = clean[name].quantile(0.97)
    clean[name] = clean[name].clip(lower=low, upper=high)

transform = QuantileTransformer(
    n_quantiles=50, output_distribution="normal", random_state=505
)
clean[measurements] = transform.fit_transform(clean[measurements])
clean = pd.get_dummies(clean, columns=["weather_label"], dtype=int)

target = clean["rainfall"]
inputs = clean.drop(columns=["rainfall", "station"])
a, b, c, d = train_test_split(inputs, target, test_size=0.2, random_state=505)
clean.to_csv("weather_analysis_ready.csv", index=False)
print("Final null count:", clean.isna().sum().sum())
print("Training and testing dimensions:", a.shape, b.shape)
