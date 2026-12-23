import pandas as pd

# ========================================
# STEP 8 - AT-RISK STUDENT DETECTION
# ========================================

# Load processed dataset
df = pd.read_csv("student_performance_backup.csv")

# Subjects
subjects = ["Maths", "Python", "DBMS", "English", "CN"]


# ----------------------------------------
# Function to identify at-risk students
# ----------------------------------------

def check_risk(row):

    # Condition 1: Low attendance
    low_attendance = row["Attendance"] < 65

    # Condition 2: Low overall percentage
    low_percentage = row["Percentage"] < 50

    # Condition 3: Two or more weak subjects
    weak_subjects = sum(
        row[subject] < 40
        for subject in subjects
    )

    multiple_weak_subjects = weak_subjects >= 2

    # Final risk decision
    if (
        low_attendance
        or low_percentage
        or multiple_weak_subjects
    ):
        return "At Risk"

    return "Normal"


# Apply risk detection
df["Risk_Status"] = df.apply(
    check_risk,
    axis=1
)


# ========================================
# DISPLAY RESULTS
# ========================================

print("\n========================================")
print("       AT-RISK STUDENT ANALYSIS")
print("========================================")


# Count students by risk status
risk_count = df["Risk_Status"].value_counts()

print("\nRisk Status Summary:")
print(risk_count)


# ----------------------------------------
# Get at-risk students
# ----------------------------------------

at_risk_students = df[
    df["Risk_Status"] == "At Risk"
]


print("\nNumber of At-Risk Students:")
print(len(at_risk_students))


# ----------------------------------------
# Display at-risk students
# ----------------------------------------

print("\nAt-Risk Students:")

if len(at_risk_students) > 0:

    print(
        at_risk_students[
            [
                "Student_ID",
                "Name",
                "Attendance",
                "Percentage",
                "Grade",
                "Risk_Status"
            ]
        ].sort_values(
            by="Percentage"
        ).to_string(index=False)
    )

else:

    print("No students are currently identified as at risk.")


# ----------------------------------------
# Save updated dataset
# ----------------------------------------

df.to_csv(
    "student_performance_backup.csv",
    index=False
)


print("\nUpdated dataset saved successfully.")

print("\n========================================")
print("       STEP 8 COMPLETED")
print("========================================")