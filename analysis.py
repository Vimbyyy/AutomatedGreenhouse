
# ============================================================
# AUTOMATED GREENHOUSE PROJECT
# Stage 1: Data Analysis and Temperature Prediction
# ============================================================


# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# 2. LOAD DATASET

df = pd.read_excel("data/greenhouse.xlsx")

print("\n========== DATASET OVERVIEW ==========")

print("\nFirst five observations:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())


# 3. DATA QUALITY CHECKS

print("\n========== DATA QUALITY ==========")

print("\nMissing values:")
print(df.isnull().sum())

print("\nZero values:")
print((df.select_dtypes(include="number") == 0).sum())

print("\nDuplicate records:")
print(df.duplicated().sum())


# 4. PREPARE TIMESTAMP

df["Timestamp"] = pd.to_datetime(
    df["Date"].astype(str) + " " + df["Time"].astype(str)
)

# Arrange observations chronologically
df = df.sort_values("Timestamp").reset_index(drop=True)

print("\nTime intervals between observations:")
print(df["Timestamp"].diff().value_counts().head())


# 5. GRAPH 1: GREENHOUSE TEMPERATURE

plt.figure(figsize=(12, 5))

plt.plot(df["Timestamp"], df["Tin1"], label="Tin1")
plt.plot(df["Timestamp"], df["Tin2"], label="Tin2")
plt.plot(df["Timestamp"], df["Tout"], label="Tout")

plt.title("Greenhouse Temperature Measurements")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")

plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 6. GRAPH 2: GREENHOUSE IRRIGATION

plt.figure(figsize=(12, 5))

plt.plot(df["Timestamp"], df["Irr"])

plt.title("Greenhouse Irrigation Measurements")
plt.xlabel("Time")
plt.ylabel("Irrigation reading")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 7. GRAPH 3: CORRELATION HEATMAP

# Select numerical variables
numeric_df = df.select_dtypes(include="number")

# Remove variables with no variation
numeric_df = numeric_df.loc[
    :, numeric_df.nunique() > 1
]

# Calculate correlation
correlation = numeric_df.corr()

print("\n========== CORRELATION MATRIX ==========")
print(correlation)

plt.figure(figsize=(10, 8))

plt.imshow(
    correlation,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Greenhouse Variable Correlation")

plt.tight_layout()
plt.show()


# 8. CREATE FUTURE TEMPERATURE TARGET

# Predict Tin1 ten observations into the future
# This represents 10 minutes if observations are
# consistently one minute apart.

df["Future_Temperature"] = df["Tin1"].shift(-10)

# Remove observations without future targets
df = df.dropna(
    subset=["Future_Temperature"]
).reset_index(drop=True)


# 9. SELECT INPUT FEATURES (X) AND TARGET (y)

X = df[
    ["Tin1", "Tout", "Hin1", "Irr", "Wv"]
]

y = df["Future_Temperature"]


# 10. SPLIT DATA INTO TRAINING AND TESTING SETS

# Maintain chronological order
split_index = int(len(df) * 0.8)

# Leave a 10-observation gap between training and testing
X_train = X.iloc[:split_index - 10]
y_train = y.iloc[:split_index - 10]

X_test = X.iloc[split_index:]
y_test = y.iloc[split_index:]

print("\n========== DATA SPLITTING ==========")

print("Training observations:", X_train.shape)
print("Testing observations:", X_test.shape)


# 11. TRAIN LINEAR REGRESSION MODEL

model = LinearRegression()

model.fit(X_train, y_train)

print("\nLinear Regression training completed!")

joblib.dump(model, "greenhouse_model.pkl")

print("Model saved successfully!")


# 12. MAKE TEMPERATURE PREDICTIONS

predictions = model.predict(X_test)


# 13. EVALUATE MODEL PERFORMANCE

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\n========== MODEL EVALUATION ==========")

print(f"Mean Absolute Error (MAE): {mae:.4f} °C")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f} °C")
print(f"R2 Score: {r2:.4f}")


# 14. DISPLAY ACTUAL VS PREDICTED TEMPERATURES

results = pd.DataFrame({
    "Actual Temperature": y_test.values,
    "Predicted Temperature": predictions
})

print("\n========== PREDICTION RESULTS ==========")
print(results.head(15))


# 15. GRAPH: ACTUAL VS PREDICTED TEMPERATURE

plt.figure(figsize=(12, 5))

plt.plot(
    y_test.values[:200],
    label="Actual Temperature"
)

plt.plot(
    predictions[:200],
    label="Predicted Temperature"
)

plt.title("Actual vs Predicted Greenhouse Temperature")
plt.xlabel("Test observations")
plt.ylabel("Temperature (°C)")

plt.legend()
plt.tight_layout()
plt.show()


print(" DATA ANALYSIS COMPLETED")

# Baseline: predict future temperature using current temperature
baseline_predictions = X_test["Tin1"]

baseline_mae = mean_absolute_error(y_test, baseline_predictions)
baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_predictions))
baseline_r2 = r2_score(y_test, baseline_predictions)

print("\nBASELINE RESULTS")
print("MAE:", baseline_mae)
print("RMSE:", baseline_rmse)
print("R2:", baseline_r2)

