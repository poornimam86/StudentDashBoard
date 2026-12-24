"""CSV stands for Comma-Separated Values. It stores data in a tabular format.

For example, our student dataset looks like this:
Student Dataset
Student_ID	Name	Python	Java
101	Rishi	85	90
102	Saanvi	92	88
103	Rahul	78	82

Each row represents one student, and each column represents one attribute.
Step 1: Creating a CSV file
Python provides a built-in module called csv.

Explain:
- import csv – imports the CSV module.
- csv.writer() – creates a writer object.
- writerow() – writes one row.
- writerows() – writes multiple rows."""

import csv
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Student_ID", "Name", "Python", "Java"])
    writer.writerow([101, "Rishi", 85, 90])
    writer.writerow([102, "Saanvi", 92, 88])
    writer.writerow([103, "Rahul", 78, 82])
print("CSV file created successfully")

#For Retrieve the stored student infomation

import csv
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

#Step 3: Reading CSV using column names
#There is another useful method called DictReader().

import csv
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print("Student Name:", row["Name"])
        print("Python Marks:", row["Python"])
        print("Java Marks:", row["Java"])

