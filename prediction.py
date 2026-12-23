import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ========================================
# STEP 9 - MACHINE LEARNING
# ========================================

print("\n========================================")
print("   STUDENT PERFORMANCE PREDICTION")
print("========================================")


# ----------------------------------------
# 1. LOAD DATA
# ----------------------------------------

df = pd.read_csv("student_performance_backup.csv")

print("\nDataset loaded successfully.")

print("Number of students:", len(df))


# ----------------------------------------
# 2. SELECT FEATURES
# ----------------------------------------

features = [
    "Attendance",
    "Study_Hours",
    "Assignment_Score",
    "Internal_Score",
    "Midterm_Score",
    "Previous_Percentage"
]


# Target variable
target = "Percentage"


X = df[features]
y = df[target]


# ----------------------------------------
# 3. SPLIT DATA
# ----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# ----------------------------------------
# 4. CREATE MODEL
# ----------------------------------------

model = LinearRegression()


# ----------------------------------------
# 5. TRAIN MODEL
# ----------------------------------------

model.fit(X_train, y_train)

print("\nModel trained successfully.")


# ----------------------------------------
# 6. MAKE PREDICTIONS
# ----------------------------------------

y_pred = model.predict(X_test)


# ----------------------------------------
# 7. MODEL EVALUATION
# ----------------------------------------

mae = mean_absolute_error(
    y_test,
    y_pred
)

mse = mean_squared_error(
    y_test,
    y_pred
)

rmse = mse ** 0.5

r2 = r2_score(
    y_test,
    y_pred
)


print("\n========================================")
print("       MODEL PERFORMANCE")
print("========================================")

print("Mean Absolute Error:", round(mae, 2))
print("Root Mean Squared Error:", round(rmse, 2))
print("R² Score:", round(r2, 2))


# ----------------------------------------
# 8. COMPARE ACTUAL VS PREDICTED
# ----------------------------------------

results = pd.DataFrame({
    "Actual_Percentage": y_test.values,
    "Predicted_Percentage": y_pred
})


results["Predicted_Percentage"] = results[
    "Predicted_Percentage"
].round(2)


print("\n========================================")
print("     ACTUAL VS PREDICTED")
print("========================================")

print(results.head(10).to_string(index=False))


# ----------------------------------------
# 9. PREDICT A SAMPLE STUDENT
# ----------------------------------------

sample_student = pd.DataFrame({
    "Attendance": [85],
    "Study_Hours": [5],
    "Assignment_Score": [80],
    "Internal_Score": [78],
    "Midterm_Score": [82],
    "Previous_Percentage": [75]
})


predicted_percentage = model.predict(
    sample_student
)[0]


print("\n========================================")
print("       SAMPLE PREDICTION")
print("========================================")

print("Attendance: 85%")
print("Study Hours: 5")
print("Assignment Score: 80")
print("Internal Score: 78")
print("Midterm Score: 82")
print("Previous Percentage: 75%")

print(
    "\nPredicted Final Percentage:",
    round(predicted_percentage, 2),
    "%"
)


print("\n========================================")
print("       STEP 9 COMPLETED")
print("========================================")