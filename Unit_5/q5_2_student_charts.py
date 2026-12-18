# Name: Pakalapati Sahithi
# Roll No:10939
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

"""
Pandas + Matplotlib: bar chart, pie chart and histogram saved as high-DPI PNG files.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------- 1. Create data for 24 students across 5 subjects ----------
np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
students = [f"Student {i:02d}" for i in range(1, 25)]

df = pd.DataFrame(np.random.randint(35, 100, size=(24, 5)), columns=subjects, index=students)

# ---------- 2. Calculations ----------
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 85:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)

subject_avg = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
grade_counts = grade_counts[grade_counts > 0]          # keep only grades that actually occur

print(df.head(10))
print("\nSubject averages:\n", subject_avg.round(2))
print("\nGrade distribution:\n", grade_counts)

# ---------- 3a. Bar chart: average marks per subject ----------
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
fig1, ax1 = plt.subplots(figsize=(8, 5))
bars = ax1.bar(subject_avg.index, subject_avg.values, color=colors, edgecolor="black")
for bar in bars:                                           # value labels on top of each bar
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.8,
             f"{bar.get_height():.1f}", ha="center", fontweight="bold")
ax1.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax1.set_xlabel("Subject")
ax1.set_ylabel("Average Marks")
ax1.set_ylim(0, 100)
ax1.grid(axis="y", linestyle="--", alpha=0.6)
ax1.legend(bars, subject_avg.index, title="Subjects", loc="upper right", ncol=5, fontsize=8)
fig1.tight_layout()
fig1.savefig("bar_chart.png", dpi=300)

# ---------- 3b. Pie chart: grade distribution, top slice exploded ----------
fig2, ax2 = plt.subplots(figsize=(7, 7))
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
wedges, texts, autotexts = ax2.pie(grade_counts.values, labels=grade_counts.index,
                                   autopct="%1.1f%%", explode=explode, startangle=90,
                                   shadow=True, colors=plt.cm.Set2.colors)
ax2.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax2.legend(wedges, [f"Grade {g}: {int(c)} students" for g, c in grade_counts.items()],
           title="Grades", loc="center left", bbox_to_anchor=(1.0, 0.5))
fig2.tight_layout()
fig2.savefig("pie_chart.png", dpi=300)

# ---------- 3c. Histogram: distribution of overall percentages ----------
fig3, ax3 = plt.subplots(figsize=(8, 5))
ax3.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.85,
         label="Students")
ax3.axvline(df["Percentage"].mean(), color="red", linestyle="--", linewidth=2,
            label=f"Mean = {df['Percentage'].mean():.1f}%")
ax3.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax3.set_xlabel("Percentage")
ax3.set_ylabel("Number of Students")
ax3.grid(linestyle="--", alpha=0.6)
ax3.legend()
fig3.tight_layout()
fig3.savefig("histogram.png", dpi=300)

print("\nSaved bar_chart.png, pie_chart.png and histogram.png")
plt.show()
