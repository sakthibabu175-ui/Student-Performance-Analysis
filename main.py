
import os
import pandas as pd
import matplotlib.pyplot as plt


# STEP 1: LOAD STUDENT DATASET

data = pd.read_csv("dataset/students.csv")

print("\n========== STUDENT PERFORMANCE DATA ==========")
print(data)


# STEP 2: CALCULATE AVERAGE MARKS

data["Average"] = data[
    ["Python", "Statistics", "Data_Science"]
].mean(axis=1)

print("\n========== STUDENT AVERAGE MARKS ==========")
print(data[["Name", "Average"]].round(2))


# STEP 3: CREATE GRADING FUNCTION

def assign_grade(average):

    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# STEP 4: ASSIGN GRADES

data["Grade"] = data["Average"].apply(assign_grade)

print("\n========== STUDENT GRADES ==========")
print(data[["Name", "Average", "Grade"]].round(2))


# STEP 5: CHECK MISSING VALUES

print("\n========== MISSING VALUES ANALYSIS ==========")

missing_values = data.isnull().sum()

print(missing_values)

total_missing = missing_values.sum()

print("\nTotal Missing Values:", total_missing)


# STEP 6: CREATE CHARTS FOLDER

os.makedirs("charts", exist_ok=True)


# STEP 7: CREATE BAR CHART

plt.figure(figsize=(10, 5))

plt.bar(data["Name"], data["Average"])

plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.ylim(0, 100)

plt.tight_layout()

plt.savefig("charts/student_performance.png", dpi=300)

plt.close()

print("\nBar chart saved successfully!")


# STEP 8: CREATE PIE CHART

grade_counts = data["Grade"].value_counts().sort_index()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Grade Distribution")

plt.tight_layout()

plt.savefig("charts/grade_distribution.png", dpi=300)

plt.close()

print("Pie chart saved successfully!")


# STEP 9: DISPLAY GRADE DISTRIBUTION

print("\n========== GRADE DISTRIBUTION ==========")

print(grade_counts)


# STEP 10: DISPLAY PROJECT SUMMARY

print("\n========== PROJECT SUMMARY ==========")

print("Total Students:", len(data))

print("Highest Average:", round(data["Average"].max(), 2))

print("Lowest Average:", round(data["Average"].min(), 2))

print("Class Average:", round(data["Average"].mean(), 2))

print("Total Missing Values:", total_missing)


# STEP 11: FINAL MESSAGE

print("\nBoth charts saved inside the charts folder.")

print("\n========== STUDENT PERFORMANCE ANALYSIS COMPLETED ==========")
