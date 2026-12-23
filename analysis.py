import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

print("========================================")
print("   STUDENT PERFORMANCE ANALYTICS")
print("========================================")

# 1. Display first 5 rows
print("\n1. FIRST 5 RECORDS")
print(df.head())

# 2. Dataset shape
print("\n2. DATASET SHAPE")
print("Number of students:", df.shape[0])
print("Number of columns:", df.shape[1])

# 3. Column names
print("\n3. COLUMN NAMES")
print(df.columns.tolist())

# 4. Dataset information
print("\n4. DATASET INFORMATION")
print(df.info())

# 5. Check missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Check duplicate records
print("\n6. DUPLICATE RECORDS")
print("Number of duplicate rows:", df.duplicated().sum())

# 7. Basic statistics
print("\n7. BASIC STATISTICS")
print(df.describe())

# 8. Check unique values in Gender
print("\n8. GENDER VALUES")
print(df["Gender"].value_counts())

# 9. Check attendance range
print("\n9. ATTENDANCE RANGE")
print("Minimum Attendance:", df["Attendance"].min())
print("Maximum Attendance:", df["Attendance"].max())

# 10. Check marks range
subjects = ["Maths", "Python", "DBMS", "English", "CN"]

print("\n10. SUBJECT MARKS RANGE")

for subject in subjects:
    print(
        subject,
        "→ Minimum:",
        df[subject].min(),
        "Maximum:",
        df[subject].max()
    )

print("\n========================================")
print("       DATA INSPECTION COMPLETED")
print("========================================")

# ========================================
# STEP 5 - PERFORMANCE CALCULATION
# ========================================

# Subjects used for calculating total marks
subjects = ["Maths", "Python", "DBMS", "English", "CN"]

# Calculate total marks
df["Total_Marks"] = df[subjects].sum(axis=1)

# Calculate percentage
df["Percentage"] = df["Total_Marks"] / len(subjects)

# Function to calculate grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Apply grade calculation
df["Grade"] = df["Percentage"].apply(calculate_grade)


# Function to calculate performance category
def calculate_performance(percentage):

    if percentage >= 80:
        return "Excellent"
    elif percentage >= 70:
        return "Good"
    elif percentage >= 60:
        return "Average"
    elif percentage >= 50:
        return "Below Average"
    else:
        return "Poor"


# Apply performance calculation
df["Performance"] = df["Percentage"].apply(calculate_performance)


# Calculate Pass / Fail
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)


# Display results
print("\n========================================")
print("       PERFORMANCE CALCULATION")
print("========================================")

print("\nStudent Performance:")

print(
    df[
        [
            "Student_ID",
            "Name",
            "Total_Marks",
            "Percentage",
            "Grade",
            "Performance",
            "Result"
        ]
    ].head(10)
)


# Display average percentage
print("\nAverage Percentage:", round(df["Percentage"].mean(), 2))

# Display highest percentage
print("Highest Percentage:", round(df["Percentage"].max(), 2))

# Display lowest percentage
print("Lowest Percentage:", round(df["Percentage"].min(), 2))

# Display pass percentage
pass_percentage = (df["Result"] == "Pass").mean() * 100

print("Pass Percentage:", round(pass_percentage, 2), "%")


# Save updated dataset
df.to_csv("student_performance_backup.csv", index=False)

print("\nUpdated dataset saved as: student_performance_backup.csv")

print("\n========================================")
print("      STEP 5 COMPLETED SUCCESSFULLY")
print("========================================")

# ========================================
# STEP 6 - EXPLORATORY DATA ANALYSIS
# ========================================

print("\n========================================")
print("       STEP 6 - DATA ANALYSIS")
print("========================================")


# ----------------------------------------
# 1. CLASS PERFORMANCE
# ----------------------------------------

print("\n1. CLASS PERFORMANCE")

average_percentage = df["Percentage"].mean()
highest_percentage = df["Percentage"].max()
lowest_percentage = df["Percentage"].min()

print("Average Percentage:", round(average_percentage, 2), "%")
print("Highest Percentage:", round(highest_percentage, 2), "%")
print("Lowest Percentage:", round(lowest_percentage, 2), "%")


# ----------------------------------------
# 2. TOP 10 STUDENTS
# ----------------------------------------

print("\n2. TOP 10 STUDENTS")

top_students = df.sort_values(
    by="Percentage",
    ascending=False
).head(10)

print(
    top_students[
        [
            "Student_ID",
            "Name",
            "Percentage",
            "Grade",
            "Performance"
        ]
    ].to_string(index=False)
)


# ----------------------------------------
# 3. SUBJECT-WISE AVERAGE
# ----------------------------------------

print("\n3. SUBJECT-WISE AVERAGE")

subjects = ["Maths", "Python", "DBMS", "English", "CN"]

subject_averages = df[subjects].mean().sort_values(
    ascending=False
)

for subject, average in subject_averages.items():
    print(subject, ":", round(average, 2))


# ----------------------------------------
# 4. BEST PERFORMING SUBJECT
# ----------------------------------------

best_subject = subject_averages.idxmax()
best_subject_average = subject_averages.max()

print("\n4. BEST PERFORMING SUBJECT")
print(
    best_subject,
    "with average marks:",
    round(best_subject_average, 2)
)


# ----------------------------------------
# 5. LOWEST PERFORMING SUBJECT
# ----------------------------------------

worst_subject = subject_averages.idxmin()
worst_subject_average = subject_averages.min()

print("\n5. LOWEST PERFORMING SUBJECT")
print(
    worst_subject,
    "with average marks:",
    round(worst_subject_average, 2)
)


# ----------------------------------------
# 6. PERFORMANCE CATEGORY
# ----------------------------------------

print("\n6. PERFORMANCE CATEGORY")

performance_count = df["Performance"].value_counts()

print(performance_count)


# ----------------------------------------
# 7. PASS / FAIL ANALYSIS
# ----------------------------------------

print("\n7. PASS / FAIL ANALYSIS")

result_count = df["Result"].value_counts()

print(result_count)

pass_count = (df["Result"] == "Pass").sum()
fail_count = (df["Result"] == "Fail").sum()

print("Number of Passed Students:", pass_count)
print("Number of Failed Students:", fail_count)


# ----------------------------------------
# 8. ATTENDANCE ANALYSIS
# ----------------------------------------

print("\n8. ATTENDANCE ANALYSIS")

average_attendance = df["Attendance"].mean()

print(
    "Average Attendance:",
    round(average_attendance, 2),
    "%"
)


# ----------------------------------------
# 9. STUDY HOURS ANALYSIS
# ----------------------------------------

print("\n9. STUDY HOURS ANALYSIS")

average_study_hours = df["Study_Hours"].mean()

print(
    "Average Study Hours:",
    round(average_study_hours, 2),
    "hours"
)


# ----------------------------------------
# 10. ATTENDANCE VS PERFORMANCE
# ----------------------------------------

print("\n10. ATTENDANCE VS PERFORMANCE")

attendance_correlation = df[
    "Attendance"
].corr(
    df["Percentage"]
)

print(
    "Correlation between Attendance and Percentage:",
    round(attendance_correlation, 2)
)


# ----------------------------------------
# 11. STUDY HOURS VS PERFORMANCE
# ----------------------------------------

print("\n11. STUDY HOURS VS PERFORMANCE")

study_correlation = df[
    "Study_Hours"
].corr(
    df["Percentage"]
)

print(
    "Correlation between Study Hours and Percentage:",
    round(study_correlation, 2)
)


print("\n========================================")
print("       STEP 6 COMPLETED")
print("========================================")