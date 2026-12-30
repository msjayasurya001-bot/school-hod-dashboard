
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# PAGE SETTINGS
st.set_page_config(
    page_title="HOD Dashboard",
    layout="wide"
)

# DASHBOARD DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #F5F6FA;
    color: #252525;
}

[data-testid="stSidebar"] {
    background-color: #25204A;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3, h4 {
    color: #1A237E !important;
    font-weight: bold !important;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #E8E6F0;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.05);
}

/* KPI LABEL COLOUR */
[data-testid="stMetricLabel"] {
    color: #333333 !important;
    font-weight: 600 !important;
}

[data-testid="stMetricLabel"] p {
    color: #333333 !important;
}

/* KPI VALUE COLOUR */
[data-testid="stMetricValue"] {
    color: #1A237E !important;
    font-size: 25px;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)


# READ EXCEL FILE
file = Path(__file__).parent / "students.xlsx"

df = pd.read_excel(file, engine="openpyxl")

subjects = [
    "Tamil", "English", "Maths",
    "Science", "Computer"
]


# CALCULATE PERFORMANCE
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

df["Pass Count"] = (df[subjects] >= 35).sum(axis=1)
df["Fail Count"] = (df[subjects] < 35).sum(axis=1)

df["Result"] = df[subjects].ge(35).all(axis=1).map(
    {True: "PASS", False: "FAIL"}
)

df["Rank"] = df["Total"].rank(
    ascending=False,
    method="min"
).astype(int)

df = df.sort_values("Total", ascending=False)


# KPI VALUES
total_students = len(df)

average_marks = df["Average"].mean() if total_students else 0

pass_count = (df["Result"] == "PASS").sum()
fail_count = (df["Result"] == "FAIL").sum()


# TOPPER DETAILS
if not df.empty:
    topper = df.iloc[0]
    topper_name = topper["Name"]
    topper_total = topper["Total"]
else:
    topper_name = "N/A"
    topper_total = 0


# 25 KPI OPTIONS
chart_options = {
    1: "Tamil Pass Count",
    2: "English Pass Count",
    3: "Maths Pass Count",
    4: "Science Pass Count",
    5: "Computer Pass Count",
    6: "Top 5 Students",
    7: "Top 10 Students",
    8: "Bottom 5 Students",
    9: "Bottom 10 Students",
    10: "First Rank Student",
    11: "Second Rank Student",
    12: "Third Rank Student",
    13: "Student-wise Total Marks",
    14: "Student-wise Average Marks",
    15: "Student Ranking",
    16: "Excellent Performers",
    17: "Good Performers",
    18: "Average Performers",
    19: "Poor Performers",
    20: "Consistent Performers",
    21: "Weak Performers",
    22: "Students Passing All Subjects",
    23: "Students Failing One Subject",
    24: "Students Failing Multiple Subjects",
    25: "Students Scoring Full Marks"
}


# HOD SIDEBAR
st.sidebar.markdown("## HOD PANEL")
st.sidebar.caption("School Management System")
st.sidebar.divider()

page = st.sidebar.radio(
    "Dashboard Navigation",
    [
        "Dashboard",
        "Student Performance",
        "KPI Analytics"
    ],
    key="hod_navigation"
)


# HOD HEADER
st.markdown("""
<style>
.hod-header {
    background: linear-gradient(90deg, #35265F, #604399);
    padding: 45px 40px;
    border-radius: 20px;
    margin-bottom: 25px;
}

.hod-header h1 {
    color: #FFFFFF !important;
    font-size: 48px;
    font-weight: bold;
    margin: 0;
}

.hod-header p {
    color: #FFFFFF !important;
    font-size: 20px;
    margin-top: 25px;
}
</style>

<div class="hod-header">
    <h1>HOD Dashboard</h1>
    <p>Student Management & Performance Analytics</p>
</div>
""", unsafe_allow_html=True)


# =================================
# PAGE 1 - DASHBOARD
# =================================

if page == "Dashboard":

    st.subheader("Overall Performance Summary")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Students", total_students)
    col2.metric("Average Marks", round(average_marks, 2))
    col3.metric("Pass Students", pass_count)
    col4.metric("Fail Students", fail_count)
    col5.metric("Topper Name", topper_name)

    st.caption(f"🏆 Topper Total Marks: {topper_total}")

    st.divider()

    # ORIGINAL PERFORMANCE CHARTS
    st.subheader("Student Performance Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Overall Result Analysis")

        if total_students > 0:

            result_count = df["Result"].value_counts()

            fig, ax = plt.subplots(figsize=(7, 5))

            ax.pie(
                result_count,
                labels=result_count.index,
                autopct="%1.1f%%",
                startangle=90,
                wedgeprops={
                    "width": 0.42,
                    "edgecolor": "white",
                    "linewidth": 3
                }
            )

            ax.text(
                0, 0,
                str(total_students),
                ha="center",
                va="center",
                fontsize=25,
                fontweight="bold"
            )

            ax.set_title("Student Result Distribution")

            st.pyplot(fig)
            plt.close(fig)

    with col2:

        st.markdown("#### Subject-wise Average")

        subject_average = df[subjects].mean()

        fig, ax = plt.subplots(figsize=(7, 5))

        bars = ax.bar(
            subject_average.index,
            subject_average.values,
            color=[
                "#6554C0",
                "#36A2EB",
                "#FF9F40",
                "#2EBFA5",
                "#E76F9A"
            ]
        )

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                f"{height:.1f}",
                ha="center",
                fontweight="bold"
            )

        ax.axhline(
            y=35,
            color="red",
            linestyle="--",
            label="Pass Mark"
        )

        ax.set_ylim(0, 110)
        ax.set_ylabel("Average Marks")
        ax.set_title("Subject Performance")
        ax.legend()

        st.pyplot(fig)
        plt.close(fig)


    # =================================
    # NEW CHART 1 - SUBJECT PASS / FAIL
    # =================================

    st.divider()

    st.subheader("Subject-wise Pass and Fail Analysis")

    subject_pass = (df[subjects] >= 35).sum()
    subject_fail = (df[subjects] < 35).sum()

    fig, ax = plt.subplots(figsize=(11, 5))

    x = range(len(subjects))
    width = 0.35

    bars1 = ax.bar(
        [i - width / 2 for i in x],
        subject_pass.values,
        width,
        label="PASS",
        color="#2EBFA5"
    )

    bars2 = ax.bar(
        [i + width / 2 for i in x],
        subject_fail.values,
        width,
        label="FAIL",
        color="#FF7675"
    )

    ax.bar_label(bars1, padding=3)
    ax.bar_label(bars2, padding=3)

    ax.set_xticks(list(x))
    ax.set_xticklabels(subjects)

    ax.set_ylabel("Number of Students")
    ax.set_title("Subject-wise Pass vs Fail Comparison")

    ax.legend()
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


    # =================================
    # NEW CHART 2 - WEAK STUDENT ANALYSIS
    # =================================

    st.divider()

    st.subheader("Weak Student Analysis")

    weak_students = df[df["Fail Count"] >= 2].copy()

    if not weak_students.empty:

        weak_students = weak_students.sort_values(
            "Fail Count",
            ascending=False
        ).head(10)

        fig, ax = plt.subplots(figsize=(11, 5))

        bars = ax.barh(
            weak_students["Name"],
            weak_students["Fail Count"],
            color="#E76F51"
        )

        ax.bar_label(bars, padding=4)

        ax.set_xlabel("Number of Failed Subjects")
        ax.set_title("Top 10 Students Requiring Attention")

        ax.invert_yaxis()
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.warning(
            f"Students requiring attention: "
            f"{len(df[df['Fail Count'] >= 2])}"
        )

        st.markdown("#### Weak Student Details")

        st.dataframe(
            weak_students[
                [
                    "ID",
                    "Name",
                    "Total",
                    "Average",
                    "Fail Count",
                    "Result"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success(
            "No students failed in two or more subjects!"
        )


# =================================
# PAGE 2 - STUDENT PERFORMANCE
# =================================

elif page == "Student Performance":

    st.subheader("Student Performance Details")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# =================================
# PAGE 3 - KPI ANALYTICS
# =================================

elif page == "KPI Analytics":

    st.subheader("Student KPI Performance Analytics")

    chart_number = st.sidebar.selectbox(
        "Select Your KPI Chart",
        options=list(chart_options.keys()),
        format_func=lambda x: f"{x}. {chart_options[x]}"
    )

    chart_name = chart_options[chart_number]

    st.markdown(f"### {chart_name}")

    fig, ax = plt.subplots(figsize=(10, 5))

    # SUBJECT PASS COUNT
    if chart_number in [1, 2, 3, 4, 5]:

        subject = subjects[chart_number - 1]

        passed = (df[subject] >= 35).sum()
        failed = (df[subject] < 35).sum()

        ax.bar(
            ["PASS", "FAIL"],
            [passed, failed],
            color=["#2EBFA5", "#FF7675"]
        )

        ax.set_ylabel("Number of Students")

    # TOP STUDENTS
    elif chart_number in [6, 7]:

        result = df.head(5 if chart_number == 6 else 10)

        ax.bar(result["Name"], result["Total"])
        ax.tick_params(axis="x", rotation=45)

    # BOTTOM STUDENTS
    elif chart_number in [8, 9]:

        result = df.tail(5 if chart_number == 8 else 10)
        result = result.sort_values("Total")

        ax.bar(result["Name"], result["Total"])
        ax.tick_params(axis="x", rotation=45)

    # RANK STUDENTS
    elif chart_number in [10, 11, 12]:

        rank = chart_number - 9

        result = df[df["Rank"] == rank]

        ax.bar(result["Name"], result["Total"])
        ax.tick_params(axis="x", rotation=45)

    # TOTAL, AVERAGE AND RANK
    elif chart_number in [13, 14, 15]:

        column = {
            13: "Total",
            14: "Average",
            15: "Rank"
        }[chart_number]

        ax.bar(df["Name"], df[column])
        ax.tick_params(axis="x", rotation=45)

    # PERFORMANCE CATEGORY
    elif chart_number in [16, 17, 18, 19]:

        if chart_number == 16:

            result = df[df["Average"] >= 90]

        elif chart_number == 17:

            result = df[
                (df["Average"] >= 70) &
                (df["Average"] < 90)
            ]

        elif chart_number == 18:

            result = df[
                (df["Average"] >= 50) &
                (df["Average"] < 70)
            ]

        else:

            result = df[df["Average"] < 50]

        ax.bar(result["Name"], result["Average"])
        ax.tick_params(axis="x", rotation=45)

    # CONSISTENT PERFORMERS
    elif chart_number == 20:

        result = df[
            (df[subjects].max(axis=1) -
             df[subjects].min(axis=1)) <= 15
        ]

        ax.bar(result["Name"], result["Average"])
        ax.tick_params(axis="x", rotation=45)

    # WEAK PERFORMERS
    elif chart_number == 21:

        result = df[df["Fail Count"] >= 2]

        ax.bar(result["Name"], result["Fail Count"])
        ax.tick_params(axis="x", rotation=45)

    # PASS ALL SUBJECTS
    elif chart_number == 22:

        result = df[df["Fail Count"] == 0]

        ax.bar(result["Name"], result["Total"])
        ax.tick_params(axis="x", rotation=45)

    # FAIL ONE SUBJECT
    elif chart_number == 23:

        result = df[df["Fail Count"] == 1]

        ax.bar(result["Name"], result["Fail Count"])
        ax.tick_params(axis="x", rotation=45)

    # FAIL MULTIPLE SUBJECTS
    elif chart_number == 24:

        result = df[df["Fail Count"] >= 2]

        ax.bar(result["Name"], result["Fail Count"])
        ax.tick_params(axis="x", rotation=45)

    # FULL MARKS
    elif chart_number == 25:

        result = df[(df[subjects] == 100).any(axis=1)]

        ax.bar(result["Name"], result["Total"])
        ax.tick_params(axis="x", rotation=45)

    ax.set_title(chart_name)
    ax.set_ylabel("Performance")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.success("KPI Analysis Completed Successfully!")
