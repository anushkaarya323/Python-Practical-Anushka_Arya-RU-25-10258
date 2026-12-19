
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create student DataFrame (25 students)

data = {
    "Student": [
        "Amit", "Priya", "Rahul", "Sneha", "Rohan",
        "Neha", "Karan", "Pooja", "Vikas", "Anjali",
        "Arjun", "Meena", "Ravi", "Simran", "Deepak",
        "Kavita", "Nitin", "Isha", "Manish", "Riya",
        "Varun", "Asha", "Mohit", "Tina", "Sahil"
    ],

    "Python": [
        85, 92, 65, 78, 55, 88, 45, 95, 72, 81,
        68, 90, 75, 82, 48, 87, 70, 96, 60, 79,
        84, 52, 91, 73, 66
    ],

    "Java": [
        80, 95, 70, 75, 58, 90, 42, 88, 74, 85,
        65, 93, 78, 80, 50, 89, 72, 94, 62, 77,
        86, 55, 92, 71, 68
    ],

    "DBMS": [
        75, 88, 68, 82, 60, 85, 48, 92, 70, 80,
        72, 91, 77, 84, 45, 86, 73, 95, 65, 78,
        83, 57, 90, 74, 69
    ],

    "Mathematics": [
        90, 85, 72, 80, 52, 92, 40, 96, 76, 83,
        70, 89, 79, 86, 47, 88, 75, 93, 64, 81,
        87, 54, 94, 72, 67
    ],

    "English": [
        82, 90, 75, 85, 65, 88, 55, 94, 78, 86,
        72, 92, 80, 89, 58, 91, 77, 95, 68, 84,
        88, 62, 93, 76, 70
    ]
}

df = pd.DataFrame(data)

print("STUDENT DATAFRAME")
print(df)

# 2. Calculate subject averages
subjects = [
    "Python", "Java", "DBMS",
    "Mathematics", "English"
]

subject_avg = df[subjects].mean()

print("\nSUBJECT-WISE AVERAGES")
print(subject_avg)

# 3. Calculate total marks and percentage
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)

# 4. Assign grades

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\nSTUDENT PERFORMANCE REPORT")
print(df[["Student", "Total", "Percentage", "Grade"]])

# 5. Calculate grade distribution
grade_count = df["Grade"].value_counts().sort_index()

print("\nGRADE DISTRIBUTION")
print(grade_count)

# =====================================
# CHART 1: BAR CHART
# Average marks per subject
# =====================================

plt.figure(figsize=(10, 6))

colors = [
    "skyblue", "orange", "lightgreen",
    "salmon", "violet"
]

bars = plt.bar(
    subject_avg.index,
    subject_avg.values,
    color=colors,
    edgecolor="black",
    label="Average Marks"
)

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.1f}",
        ha="center",
        fontsize=10
    )

plt.title("Average Marks per Subject",
          fontsize=16, fontweight="bold")

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig("subject_bar_chart.png", dpi=300)
plt.show()


# =====================================
# CHART 2: PIE CHART
# Grade distribution
# =====================================

plt.figure(figsize=(8, 8))

explode = [
    0.1 if grade_count.loc[grade] == grade_count.max()
    else 0
    for grade in grade_count.index
]

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True,
    wedgeprops={"edgecolor": "black"},
    textprops={"fontsize": 11}
)

plt.title(
    "Student Grade Distribution",
    fontsize=16,
    fontweight="bold"
)

plt.legend(
    grade_count.index,
    title="Grades",
    loc="best"
)

plt.tight_layout()

plt.savefig("grade_pie_chart.png", dpi=300)
plt.show()


# =====================================
# CHART 3: HISTOGRAM
# Overall percentage distribution
# =====================================

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    alpha=0.8,
    label="Number of Students"
)

plt.title(
    "Distribution of Overall Student Percentages",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig("percentage_histogram.png", dpi=300)
plt.show()


# 6. Save student performance report
df.to_csv("student_performance.csv", index=False)

print("\nAll charts and student reports saved successfully!")
