import pandas as pd
import numpy as np

# ========================================
# STUDENT PERFORMANCE DATA GENERATOR
# ========================================

np.random.seed(42)

NUMBER_OF_STUDENTS = 300


# ========================================
# BASIC STUDENT INFORMATION
# ========================================

student_ids = [
    f"S{i:03d}"
    for i in range(1, NUMBER_OF_STUDENTS + 1)
]

names = [
    f"Student_{i}"
    for i in range(1, NUMBER_OF_STUDENTS + 1)
]

gender = np.random.choice(
    ["Male", "Female"],
    NUMBER_OF_STUDENTS
)

age = np.random.randint(
    18,
    23,
    NUMBER_OF_STUDENTS
)


# ========================================
# ACADEMIC / BEHAVIORAL FEATURES
# ========================================

# Previous academic performance
previous_percentage = np.clip(
    np.random.normal(68, 12, NUMBER_OF_STUDENTS),
    35,
    95
)


# Attendance
attendance = np.clip(
    previous_percentage
    + np.random.normal(8, 10, NUMBER_OF_STUDENTS),
    45,
    100
)


# Study hours
study_hours = np.clip(
    2
    + previous_percentage / 20
    + np.random.normal(0, 1.2, NUMBER_OF_STUDENTS),
    1,
    10
)


# ========================================
# ASSESSMENT SCORES
# ========================================

# Assignment performance
assignment_score = np.clip(
    previous_percentage
    + study_hours * 2
    + np.random.normal(0, 7, NUMBER_OF_STUDENTS),
    30,
    100
)


# Internal assessment
internal_score = np.clip(
    previous_percentage
    + attendance * 0.10
    + np.random.normal(0, 7, NUMBER_OF_STUDENTS),
    30,
    100
)


# Midterm performance
midterm_score = np.clip(
    previous_percentage
    + study_hours * 1.5
    + attendance * 0.08
    + np.random.normal(0, 7, NUMBER_OF_STUDENTS),
    30,
    100
)


# ========================================
# SUBJECT MARKS
# ========================================

maths = np.clip(
    0.35 * previous_percentage
    + 0.20 * attendance
    + 0.15 * study_hours * 10
    + 0.20 * internal_score
    + 0.10 * midterm_score
    + np.random.normal(0, 5, NUMBER_OF_STUDENTS),
    20,
    100
)


python_marks = np.clip(
    0.35 * previous_percentage
    + 0.25 * study_hours * 10
    + 0.20 * assignment_score
    + 0.20 * midterm_score
    + np.random.normal(0, 5, NUMBER_OF_STUDENTS),
    20,
    100
)


dbms = np.clip(
    0.35 * previous_percentage
    + 0.20 * attendance
    + 0.20 * internal_score
    + 0.25 * midterm_score
    + np.random.normal(0, 5, NUMBER_OF_STUDENTS),
    20,
    100
)


english = np.clip(
    0.45 * previous_percentage
    + 0.20 * assignment_score
    + 0.20 * attendance
    + 0.15 * internal_score
    + np.random.normal(0, 5, NUMBER_OF_STUDENTS),
    20,
    100
)


cn = np.clip(
    0.35 * previous_percentage
    + 0.20 * study_hours * 10
    + 0.20 * internal_score
    + 0.25 * midterm_score
    + np.random.normal(0, 5, NUMBER_OF_STUDENTS),
    20,
    100
)


# ========================================
# FINAL PERCENTAGE
# ========================================

percentage = (
    0.30 * previous_percentage
    + 0.15 * attendance
    + 0.10 * (study_hours * 10)
    + 0.15 * assignment_score
    + 0.15 * internal_score
    + 0.15 * midterm_score
)

# Add natural variation
percentage += np.random.normal(
    0,
    3,
    NUMBER_OF_STUDENTS
)

percentage = np.clip(
    percentage,
    35,
    100
)


# ========================================
# TOTAL MARKS
# ========================================

total_marks = (
    maths
    + python_marks
    + dbms
    + english
    + cn
)


# ========================================
# GRADE
# ========================================

def calculate_grade(value):

    if value >= 80:
        return "A"

    elif value >= 70:
        return "B"

    elif value >= 60:
        return "C"

    elif value >= 50:
        return "D"

    else:
        return "F"


grade = [
    calculate_grade(value)
    for value in percentage
]


# ========================================
# PERFORMANCE CATEGORY
# ========================================

def calculate_performance(value):

    if value >= 80:
        return "Excellent"

    elif value >= 70:
        return "Good"

    elif value >= 60:
        return "Average"

    elif value >= 50:
        return "Below Average"

    else:
        return "Poor"


performance = [
    calculate_performance(value)
    for value in percentage
]


# ========================================
# PASS / FAIL
# ========================================

result = np.where(
    percentage >= 40,
    "Pass",
    "Fail"
)


# ========================================
# CREATE DATAFRAME
# ========================================

df = pd.DataFrame({

    "Student_ID": student_ids,

    "Name": names,

    "Gender": gender,

    "Age": age,

    "Attendance": np.round(
        attendance,
        2
    ),

    "Study_Hours": np.round(
        study_hours,
        2
    ),

    "Assignment_Score": np.round(
        assignment_score,
        2
    ),

    "Internal_Score": np.round(
        internal_score,
        2
    ),

    "Midterm_Score": np.round(
        midterm_score,
        2
    ),

    "Previous_Percentage": np.round(
        previous_percentage,
        2
    ),

    "Maths": np.round(
        maths,
        2
    ),

    "Python": np.round(
        python_marks,
        2
    ),

    "DBMS": np.round(
        dbms,
        2
    ),

    "English": np.round(
        english,
        2
    ),

    "CN": np.round(
        cn,
        2
    ),

    "Total_Marks": np.round(
        total_marks,
        2
    ),

    "Percentage": np.round(
        percentage,
        2
    ),

    "Grade": grade,

    "Performance": performance,

    "Result": result
})


# ========================================
# SAVE DATASET
# ========================================

df.to_csv(
    "data.csv",
    index=False
)

print("\n========================================")
print("       DATASET GENERATED")
print("========================================")

print(
    "Number of students:",
    len(df)
)

print(
    "Number of columns:",
    len(df.columns)
)

print(
    "\nDataset saved as: data.csv"
)

print("\n========================================")