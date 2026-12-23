import pandas as pd


# ========================================
# DATA VALIDATION
# ========================================

df = pd.read_csv(
    "student_performance_backup.csv"
)


print("\n========================================")
print("       DATA VALIDATION")
print("========================================")


# ----------------------------------------
# Dataset size
# ----------------------------------------

print(
    "\nNumber of rows:",
    len(df)
)

print(
    "Number of columns:",
    len(df.columns)
)


# ----------------------------------------
# Missing values
# ----------------------------------------

missing_values = df.isnull().sum().sum()

print(
    "\nTotal missing values:",
    missing_values
)


# ----------------------------------------
# Duplicate rows
# ----------------------------------------

duplicates = df.duplicated().sum()

print(
    "Duplicate rows:",
    duplicates
)


# ----------------------------------------
# Percentage validation
# ----------------------------------------

invalid_percentage = (
    (df["Percentage"] < 0)
    |
    (df["Percentage"] > 100)
).sum()

print(
    "Invalid percentages:",
    invalid_percentage
)


# ----------------------------------------
# Attendance validation
# ----------------------------------------

invalid_attendance = (
    (df["Attendance"] < 0)
    |
    (df["Attendance"] > 100)
).sum()

print(
    "Invalid attendance values:",
    invalid_attendance
)


# ----------------------------------------
# Result validation
# ----------------------------------------

valid_results = [
    "Pass",
    "Fail"
]

invalid_results = (
    ~df["Result"].isin(valid_results)
).sum()

print(
    "Invalid result values:",
    invalid_results
)


# ----------------------------------------
# Final result
# ----------------------------------------

if (
    missing_values == 0
    and duplicates == 0
    and invalid_percentage == 0
    and invalid_attendance == 0
    and invalid_results == 0
):

    print(
        "\n✅ DATA VALIDATION PASSED"
    )

else:

    print(
        "\n⚠️ DATA VALIDATION FAILED"
    )


print("\n========================================")
print("       VALIDATION COMPLETED")
print("========================================")