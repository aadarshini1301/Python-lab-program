# Menu-Driven Student Information System

'''students = {}

# Add Student
def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    students[roll] = {"Name": name, "Department": dept}
    print("Student added successfully.")

# View Students
def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for roll, data in students.items():
        print("Roll No:", roll,
              "| Name:", data["Name"],
              "| Department:", data["Department"])

# Search Student
def search_student():
    roll = input("Enter Roll No to search: ")

    if roll in students:
        print(students[roll])
    else:
        print("Student not found.")

# Delete Student
def delete_student():
    roll = input("Enter Roll No to delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully.")
    else:
        print("Student not found.")

# Main Menu
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")'''

# Student Record Management with List, Tuple, Dictionary and CSV

'''import csv

students = [
    {"RollNo": "101", "Name": "Anitha", "Department": "CSE", "Mark": 86},
    {"RollNo": "102", "Name": "Bala", "Department": "CSE", "Mark": 91},
    {"RollNo": "103", "Name": "Chitra", "Department": "ECE", "Mark": 78}
]

# Tuple example: fixed course details
course = ("Python", 4)
print("Course Tuple:", course)

# Write text file
with open("students.txt", "w") as file:
    for student in students:
        file.write(str(student) + "\n")

# Write CSV file
with open("students.csv", "w", newline="") as file:
    fields = ["RollNo", "Name", "Department", "Mark"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

# Read CSV file
print("\n--- Records from CSV ---")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["RollNo"], row["Name"],row["Department"], row["Mark"])'''
'''import csv

# Create student records using List and Dictionary
students = [
    {"RollNo": "101", "Name": "Anitha", "Department": "CSE", "Mark": 86},
    {"RollNo": "102", "Name": "Bala", "Department": "CSE", "Mark": 91},
    {"RollNo": "103", "Name": "Chitra", "Department": "ECE", "Mark": 78}
]

# Tuple example: fixed course details
course = ("Python", 4)
print("Course Tuple:", course)

# Write text file
with open("students.txt", "w") as file:
    for student in students:
        file.write(str(student) + "\n")

# Write CSV file
with open("students.csv", "w", newline="") as file:
    fields = ["RollNo", "Name", "Department", "Mark"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

# Read CSV file
print("\n--- Records from CSV ---")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["RollNo"], row["Name"],
              row["Department"], row["Mark"])'''
    # IoT Sensor Data Analysis using NumPy

'''import numpy as np

# Create sensor data
sensor_data = np.array([24.5, 25.1, 26.3, 27.0, 28.2,
                        29.1, 27.8, 26.5, 25.7, 30.2])

print("Sensor Data:", sensor_data)

# Calculate statistical values
print("Mean :", round(np.mean(sensor_data), 2))
print("Median :", round(np.median(sensor_data), 2))
print("Minimum :", np.min(sensor_data))
print("Maximum :", np.max(sensor_data))
print("Std. Dev. :", round(np.std(sensor_data), 2))

# Filter values above threshold
threshold = 28.0
high_values = sensor_data[sensor_data > threshold]

print("Values above", threshold, ":", high_values)'''
# Pandas Series and DataFrame

'''import pandas as pd

# Create Pandas Series
marks = pd.Series([85, 91, 78, 88, 95],
                  index=["A", "B", "C", "D", "E"])

print("--- Pandas Series ---")
print(marks)

# Create DataFrame
data = {
    "RollNo": [101, 102, 103, 104, 105],
    "Name": ["Anitha", "Bala", "Chitra", "Dinesh", "Ezhil"],
    "Department": ["CSE", "CSE", "ECE", "CSE", "ECE"],
    "Mark": [85, 91, 78, 88, 95]
}

df = pd.DataFrame(data)

print("\n--- DataFrame ---")
print(df)

# Calculate Average Mark
print("\nAverage Mark:", round(df["Mark"].mean(), 2))

# Filter students scoring above 85
print("\nStudents scoring above 85:")
print(df[df["Mark"] > 85])'''
# Data Cleaning and Exploratory Data Analysis using Pandas

'''import pandas as pd

# Create dataset
data = {
    "Name": ["Anitha", "Bala", "Chitra", "Dinesh", "Ezhil", "Fathima"],
    "Department": ["CSE", "CSE", "ECE", "CSE", "ECE", "CSE"],
    "Attendance": [92, 85, None, 88, 95, 90],
    "Mark": [86, 91, 78, None, 95, 82]
}

# Create DataFrame
df = pd.DataFrame(data)

print("--- Original Dataset ---")
print(df)

# Find missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Missing value treatment
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
df["Mark"] = df["Mark"].fillna(df["Mark"].mean())

# Remove duplicate records
df = df.drop_duplicates()

print("\n--- Cleaned Dataset ---")
print(df)

# Descriptive Statistics
print("\n--- Descriptive Statistics ---")
print(df.describe())

# Department-wise Average Marks
print("\n--- Department-wise Average Marks ---")
print(df.groupby("Department")["Mark"].mean().round(2))

# EDA Summary
print("\n--- EDA Summary ---")
print("Highest Mark :", df["Mark"].max())
print("Lowest Mark :", df["Mark"].min())
print("Average Mark :", round(df["Mark"].mean(), 2))
print("Average Attendance :", round(df["Attendance"].mean(), 2))'''



# Experiment 8: Data Cleaning and EDA
# Using Pandas and Matplotlib

'''import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from google.colab import files

# Upload CSV file
uploaded = files.upload()

df = pd.read_csv("experiment_8_student_performance.csv")

print("----- ORIGINAL DATASET -----")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# Handle missing numerical values
num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Handle missing categorical values
cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Calculate average score
df["Average_Score"] = df[
    ["Assignment_Score", "Exam_Score"]
].mean(axis=1)

# Classify student performance
df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

print("\n----- CLEANED DATASET -----")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

# Statistical analysis
print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# Department-wise analysis
dept_analysis = df.groupby(
    "Department"
)["Exam_Score"].mean()

print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# Performance distribution
print("\n----- PERFORMANCE DISTRIBUTION -----")
print(df["Performance"].value_counts())

# Visualization 1: Department-wise average score
plt.figure(figsize=(8, 5))

dept_analysis.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Department-wise Average Exam Score")
plt.xlabel("Department")
plt.ylabel("Average Exam Score")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Student performance distribution
plt.figure(figsize=(8, 5))

df["Performance"].value_counts().plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.xticks(rotation=15)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Cleaning and EDA Completed Successfully!")'''
