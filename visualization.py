import pandas as pd
import matplotlib.pyplot as plt
import os

# ========================================
# LOAD DATA
# ========================================

df = pd.read_csv("student_performance_backup.csv")

# Create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)


# ========================================
# STEP 1 - SUBJECT-WISE AVERAGE
# ========================================

subjects = ["Maths", "Python", "DBMS", "English", "CN"]

subject_average = df[subjects].mean()

plt.figure(figsize=(8, 5))

subject_average.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/subject_average.png")
plt.show()

plt.close()


# ========================================
# STEP 2 - PASS VS FAIL
# ========================================

result_count = df["Result"].value_counts()

plt.figure(figsize=(6, 6))

result_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail")

plt.ylabel("")

plt.tight_layout()

plt.savefig("charts/pass_fail.png")
plt.show()

plt.close()


# ========================================
# STEP 3 - PERFORMANCE CATEGORY
# ========================================

performance_count = df["Performance"].value_counts()

plt.figure(figsize=(8, 5))

performance_count.plot(kind="bar")

plt.title("Student Performance Categories")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("charts/performance_category.png")
plt.show()

plt.close()


# ========================================
# STEP 4 - ATTENDANCE VS PERCENTAGE
# ========================================

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Attendance"],
    df["Percentage"],
    alpha=0.7
)

plt.title("Attendance vs Percentage")
plt.xlabel("Attendance (%)")
plt.ylabel("Percentage (%)")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/attendance_vs_percentage.png")
plt.show()

plt.close()


# ========================================
# STEP 5 - STUDY HOURS VS PERCENTAGE
# ========================================

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Study_Hours"],
    df["Percentage"],
    alpha=0.7
)

plt.title("Study Hours vs Percentage")
plt.xlabel("Study Hours")
plt.ylabel("Percentage (%)")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/study_hours_vs_percentage.png")
plt.show()

plt.close()


# ========================================
# STEP 6 - TOP 10 STUDENTS
# ========================================

top_students = df.sort_values(
    by="Percentage",
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))

plt.bar(
    top_students["Name"],
    top_students["Percentage"]
)

plt.title("Top 10 Students")
plt.xlabel("Student")
plt.ylabel("Percentage (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_10_students.png")
plt.show()

plt.close()


print("\n========================================")
print("       VISUALIZATION COMPLETED")
print("========================================")

print("\nCharts saved inside the 'charts' folder.")

print("\nCreated files:")
print("1. subject_average.png")
print("2. pass_fail.png")
print("3. performance_category.png")
print("4. attendance_vs_percentage.png")
print("5. study_hours_vs_percentage.png")
print("6. top_10_students.png")