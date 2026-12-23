import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ========================================
# LOAD DATA
# ========================================

df = pd.read_csv("student_performance_backup.csv")


# ========================================
# FEATURES
# ========================================

features = [
    "Attendance",
    "Study_Hours",
    "Assignment_Score",
    "Internal_Score",
    "Midterm_Score",
    "Previous_Percentage"
]

target = "Percentage"


X = df[features]
y = df[target]


# ========================================
# TRAIN-TEST SPLIT
# ========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ========================================
# TRAIN MODEL
# ========================================

model = LinearRegression()

model.fit(
    X_train,
    y_train
)


# ========================================
# EVALUATE MODEL
# ========================================

y_pred = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    y_pred
)

rmse = mean_squared_error(
    y_test,
    y_pred
) ** 0.5

r2 = r2_score(
    y_test,
    y_pred
)


# ========================================
# DISPLAY RESULTS
# ========================================

print("\n========================================")
print("       MODEL TRAINING")
print("========================================")

print(
    "Training samples:",
    len(X_train)
)

print(
    "Testing samples:",
    len(X_test)
)

print(
    "MAE:",
    round(mae, 2)
)

print(
    "RMSE:",
    round(rmse, 2)
)

print(
    "R² Score:",
    round(r2, 2)
)


# ========================================
# SAVE MODEL
# ========================================

joblib.dump(
    model,
    "student_performance_model.pkl"
)


print("\nModel saved successfully.")

print(
    "File: student_performance_model.pkl"
)

print("\n========================================")
print("       TRAINING COMPLETED")
print("========================================")