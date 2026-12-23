import streamlit as st
import pandas as pd
import os
import joblib

# ========================================
# PAGE CONFIGURATION
# ========================================

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# ========================================
# LOAD DATA
# ========================================

DATA_FILE = "student_performance_backup.csv"

if not os.path.exists(DATA_FILE):
    st.error(
        "student_performance_backup.csv not found. "
        "Please run analysis.py and risk_analysis.py first."
    )
    st.stop()

df = pd.read_csv(DATA_FILE)

# ========================================
# LOAD MACHINE LEARNING MODEL
# ========================================

MODEL_FILE = "student_performance_model.pkl"

if os.path.exists(MODEL_FILE):

    model = joblib.load(MODEL_FILE)

else:

    model = None


# ========================================
# SIDEBAR
# ========================================

st.sidebar.title("🎓 Student Analytics")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "👨‍🎓 Student Analysis",
        "📚 Subject Analysis",
        "📈 Performance Analysis",
        "⚠️ At-Risk Students",
        "🤖 Performance Prediction",
        "📋 Student Dataset"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Student Performance Analytics\n\n"
    "Data Science Project"
)


# ========================================
# COMMON VALUES
# ========================================

subjects = [
    "Maths",
    "Python",
    "DBMS",
    "English",
    "CN"
]

average_percentage = df["Percentage"].mean()

highest_percentage = df["Percentage"].max()

pass_percentage = (
    (df["Result"] == "Pass").mean() * 100
)

at_risk_count = (
    df["Risk_Status"] == "At Risk"
).sum()


# ========================================
# DASHBOARD
# ========================================

if page == "🏠 Dashboard":

    st.title("🎓 Student Performance Analytics")

    st.write(
        "An interactive dashboard for analyzing "
        "student academic performance."
    )

    st.divider()

    # ------------------------------------
    # KPI CARDS
    # ------------------------------------

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric(
            "👨‍🎓 Students",
            len(df)
        )

    with col2:
        st.metric(
            "📊 Average",
            f"{average_percentage:.2f}%"
        )

    with col3:
        st.metric(
            "🏆 Highest",
            f"{highest_percentage:.2f}%"
        )

    with col4:
        st.metric(
            "✅ Pass %",
            f"{pass_percentage:.2f}%"
        )

    with col5:
        st.metric(
            "⚠️ At Risk",
            at_risk_count
        )

    st.divider()

    # ------------------------------------
    # QUICK INSIGHTS
    # ------------------------------------

    st.subheader("💡 Quick Insights")

    subject_average = df[subjects].mean()

    best_subject = subject_average.idxmax()
    lowest_subject = subject_average.idxmin()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success(
            f"📚 Best Subject\n\n"
            f"**{best_subject}**"
        )

    with col2:
        st.warning(
            f"📉 Needs Attention\n\n"
            f"**{lowest_subject}**"
        )

    with col3:

        average_attendance = df[
            "Attendance"
        ].mean()

        st.info(
            f"📅 Average Attendance\n\n"
            f"**{average_attendance:.2f}%**"
        )

    st.divider()

    # ------------------------------------
    # CHARTS
    # ------------------------------------

    st.subheader("📊 Performance Overview")

    col1, col2 = st.columns(2)

    with col1:

        chart = "charts/subject_average.png"

        if os.path.exists(chart):
            st.image(
                chart,
                use_container_width=True
            )

    with col2:

        chart = "charts/pass_fail.png"

        if os.path.exists(chart):
            st.image(
                chart,
                use_container_width=True
            )

    col1, col2 = st.columns(2)

    with col1:

        chart = "charts/performance_category.png"

        if os.path.exists(chart):
            st.image(
                chart,
                use_container_width=True
            )

    with col2:

        chart = "charts/top_10_students.png"

        if os.path.exists(chart):
            st.image(
                chart,
                use_container_width=True
            )


# ========================================
# STUDENT ANALYSIS
# ========================================

elif page == "👨‍🎓 Student Analysis":

    st.title("👨‍🎓 Student Analysis")

    # Search student
    search = st.text_input(
        "🔎 Search Student by ID or Name"
    )

    filtered_df = df.copy()

    if search:

        filtered_df = df[
            df["Student_ID"]
            .astype(str)
            .str.contains(
                search,
                case=False,
                na=False
            )
            |
            df["Name"]
            .astype(str)
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if len(filtered_df) == 0:

        st.warning(
            "No student found."
        )

        st.stop()

    student_id = st.selectbox(
        "Select Student",
        filtered_df["Student_ID"].tolist()
    )

    student = df[
        df["Student_ID"] == student_id
    ].iloc[0]

    # ------------------------------------
    # BASIC INFORMATION
    # ------------------------------------

    st.subheader("👤 Student Information")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.write("**Student ID**")
        st.write(student["Student_ID"])

    with col2:
        st.write("**Name**")
        st.write(student["Name"])

    with col3:
        st.write("**Gender**")
        st.write(student["Gender"])

    with col4:
        st.write("**Age**")
        st.write(student["Age"])

    st.divider()

    # ------------------------------------
    # PERFORMANCE
    # ------------------------------------

    st.subheader("📊 Academic Performance")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Percentage",
            f"{student['Percentage']:.2f}%"
        )

    with col2:
        st.metric(
            "Grade",
            student["Grade"]
        )

    with col3:
        st.metric(
            "Performance",
            student["Performance"]
        )

    with col4:
        if student["Risk_Status"] == "At Risk":
            st.error("⚠️ At Risk")
        else:
            st.success("✅ Normal")

    # ------------------------------------
    # SUBJECT MARKS
    # ------------------------------------

    st.subheader("📚 Subject Performance")

    subject_data = pd.DataFrame({
        "Subject": subjects,
        "Marks": [
            student["Maths"],
            student["Python"],
            student["DBMS"],
            student["English"],
            student["CN"]
        ]
    })

    st.bar_chart(
        subject_data.set_index("Subject")
    )

    # ------------------------------------
    # OTHER DETAILS
    # ------------------------------------

    st.subheader("📋 Academic Details")

    details = pd.DataFrame({
        "Metric": [
            "Attendance",
            "Study Hours",
            "Assignment Score",
            "Internal Score",
            "Midterm Score",
            "Previous Percentage",
            "Total Marks",
            "Result"
        ],

        "Value": [
            f"{student['Attendance']:.2f}%",
            f"{student['Study_Hours']:.2f}",
            f"{student['Assignment_Score']:.2f}",
            f"{student['Internal_Score']:.2f}",
            f"{student['Midterm_Score']:.2f}",
            f"{student['Previous_Percentage']:.2f}%",
            f"{student['Total_Marks']:.2f}",
            student["Result"]
        ]
    })

    st.dataframe(
        details,
        use_container_width=True,
        hide_index=True
    )


# ========================================
# SUBJECT ANALYSIS
# ========================================

elif page == "📚 Subject Analysis":

    st.title("📚 Subject-wise Analysis")

    subject_average = (
        df[subjects]
        .mean()
        .sort_values(ascending=False)
    )

    st.subheader("📊 Average Marks")

    st.bar_chart(subject_average)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            f"🏆 Best Subject\n\n"
            f"{subject_average.idxmax()}\n\n"
            f"Average: "
            f"{subject_average.max():.2f}"
        )

    with col2:

        st.warning(
            f"📉 Lowest Subject\n\n"
            f"{subject_average.idxmin()}\n\n"
            f"Average: "
            f"{subject_average.min():.2f}"
        )

    st.divider()

    st.subheader("📋 Subject Statistics")

    subject_stats = pd.DataFrame({
        "Subject": subjects,
        "Average": [
            df[s].mean()
            for s in subjects
        ],
        "Highest": [
            df[s].max()
            for s in subjects
        ],
        "Lowest": [
            df[s].min()
            for s in subjects
        ]
    })

    subject_stats = subject_stats.round(2)

    st.dataframe(
        subject_stats,
        use_container_width=True,
        hide_index=True
    )


# ========================================
# PERFORMANCE ANALYSIS
# ========================================

elif page == "📈 Performance Analysis":

    st.title("📈 Performance Analysis")

    # ------------------------------------
    # Performance Distribution
    # ------------------------------------

    st.subheader(
        "📊 Performance Distribution"
    )

    performance_count = (
        df["Performance"]
        .value_counts()
    )

    st.bar_chart(
        performance_count
    )

    st.divider()

    # ------------------------------------
    # Attendance vs Percentage
    # ------------------------------------

    st.subheader(
        "📅 Attendance vs Percentage"
    )

    st.scatter_chart(
        df,
        x="Attendance",
        y="Percentage"
    )

    attendance_corr = df[
        "Attendance"
    ].corr(
        df["Percentage"]
    )

    st.info(
        f"Correlation: **{attendance_corr:.2f}**"
    )

    st.divider()

    # ------------------------------------
    # Study Hours vs Percentage
    # ------------------------------------

    st.subheader(
        "⏰ Study Hours vs Percentage"
    )

    st.scatter_chart(
        df,
        x="Study_Hours",
        y="Percentage"
    )

    study_corr = df[
        "Study_Hours"
    ].corr(
        df["Percentage"]
    )

    st.info(
        f"Correlation: **{study_corr:.2f}**"
    )


# ========================================
# AT-RISK STUDENTS
# ========================================

elif page == "⚠️ At-Risk Students":

    st.title("⚠️ At-Risk Student Detection")

    at_risk = df[
        df["Risk_Status"] == "At Risk"
    ].copy()

    normal = df[
        df["Risk_Status"] == "Normal"
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "⚠️ At-Risk Students",
            len(at_risk)
        )

    with col2:
        st.metric(
            "✅ Normal Students",
            len(normal)
        )

    st.divider()

    if len(at_risk) > 0:

        st.subheader(
            "⚠️ Students Requiring Attention"
        )

        display_columns = [
            "Student_ID",
            "Name",
            "Attendance",
            "Percentage",
            "Grade",
            "Performance",
            "Risk_Status"
        ]

        st.dataframe(
            at_risk[
                display_columns
            ].sort_values(
                by="Percentage"
            ).round(2),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download At-Risk Students",
            at_risk[
                display_columns
            ].to_csv(index=False),
            file_name="at_risk_students.csv",
            mime="text/csv"
        )

    else:

        st.success(
            "🎉 No students are currently "
            "identified as at risk."
        )


# ========================================
# PERFORMANCE PREDICTION
# ========================================

elif page == "🤖 Performance Prediction":

    st.title(
        "🤖 Student Performance Prediction"
    )

    st.write(
        "Enter academic information to estimate "
        "the student's final percentage."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        attendance = st.number_input(
            "Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0
        )

        study_hours = st.number_input(
            "Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=4.0
        )

        assignment_score = st.number_input(
            "Assignment Score",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

    with col2:

        internal_score = st.number_input(
            "Internal Score",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

        midterm_score = st.number_input(
            "Midterm Score",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

        previous_percentage = st.number_input(
            "Previous Percentage",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

    st.divider()

    if st.button(
            "🔮 Predict Performance",
            use_container_width=True
    ):

        if model is None:

            st.error(
                "ML model not found. "
                "Please run train_model.py first."
            )

        else:

            input_data = pd.DataFrame({
                "Attendance": [attendance],
                "Study_Hours": [study_hours],
                "Assignment_Score": [
                    assignment_score
                ],
                "Internal_Score": [
                    internal_score
                ],
                "Midterm_Score": [
                    midterm_score
                ],
                "Previous_Percentage": [
                    previous_percentage
                ]
            })

            # Make prediction
            prediction = model.predict(
                input_data
            )[0]

            # Keep value within valid range
            prediction = max(
                0,
                min(100, prediction)
            )

            st.success(
                f"🎯 Predicted Final Percentage: "
                f"**{prediction:.2f}%**"
            )

            # Performance category

            if prediction >= 80:

                category = "Excellent"

            elif prediction >= 70:

                category = "Good"

            elif prediction >= 60:

                category = "Average"

            elif prediction >= 50:

                category = "Below Average"

            else:

                category = "Poor"

            st.info(
                f"Predicted Performance: "
                f"**{category}**"
            )

        input_data = pd.DataFrame({
            "Attendance": [attendance],
            "Study_Hours": [study_hours],
            "Assignment_Score": [assignment_score],
            "Internal_Score": [internal_score],
            "Midterm_Score": [midterm_score],
            "Previous_Percentage": [
                previous_percentage
            ]
        })

        prediction = model.predict(
            input_data
        )[0]

        prediction = max(
            0,
            min(100, prediction)
        )

        st.success(
            f"🎯 Predicted Final Percentage: "
            f"**{prediction:.2f}%**"
        )

        if prediction >= 80:
            category = "Excellent"
        elif prediction >= 70:
            category = "Good"
        elif prediction >= 60:
            category = "Average"
        elif prediction >= 50:
            category = "Below Average"
        else:
            category = "Poor"

        st.info(
            f"Predicted Performance: **{category}**"
        )


# ========================================
# STUDENT DATASET
# ========================================

elif page == "📋 Student Dataset":

    st.title("📋 Student Dataset")

    st.write(
        f"Total records: **{len(df)}**"
    )

    # ------------------------------------
    # Filters
    # ------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        gender_filter = st.multiselect(
            "Filter by Gender",
            options=df["Gender"].unique(),
            default=df["Gender"].unique()
        )

    with col2:

        performance_filter = st.multiselect(
            "Filter by Performance",
            options=df["Performance"].unique(),
            default=df["Performance"].unique()
        )

    filtered_data = df[
        (df["Gender"].isin(gender_filter))
        &
        (df["Performance"].isin(
            performance_filter
        ))
    ]

    st.write(
        f"Showing **{len(filtered_data)}** students"
    )

    st.dataframe(
        filtered_data,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ------------------------------------
    # Download Dataset
    # ------------------------------------

    csv_data = filtered_data.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Dataset",
        csv_data,
        file_name="student_performance_backup.csv",
        mime="text/csv"
    )