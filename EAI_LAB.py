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
