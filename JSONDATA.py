"""
JSON File Handling (.json)
Now introduce JSON.
JSON stands for JavaScript Object Notation.
Explain to students:
"In Python, we already learned dictionaries. JSON looks very similar to a Python dictionary. It stores information in key-value pairs."
Example:
{
    "Student_ID": 101,
    "Name": "Rishi",
    "Python": 85,
    "Java": 90
}"""
"""
Step 1: Creating a JSON file
Python provides a built-in module called json.
"""
import json
student = {
    "Student_ID": 101,
    "Name": "Rishi",
    "Python": 85,
    "Java": 90
}
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)
print("JSON file created successfully")

"""
Explain these functions:
Function	Purpose
1.import json	Imports JSON module
2.json.dump()	Writes Python data into a JSON file
3.indent=4	Makes the JSON file readable with indentation
4.json.load()	Reads JSON data from a file"""

import json
with open("student.json", "r") as file:
    data = json.load(file)  #Converts JSON data into a Python Dictionary
print(data)
print("Student Name:", data["Name"])
print("Python Marks:", data["Python"])

"""
Step 3: Storing multiple students in JSON
Now extend the previous example."""
import json
students = [
    {
        "Student_ID": 101,
        "Name": "Rishi",
        "Python": 85,
        "Java": 90
    },
    {
        "Student_ID": 102,
        "Name": "Saanvi",
        "Python": 92,
        "Java": 88
    },
    {
        "Student_ID": 103,
        "Name": "Rahul",
        "Python": 78,
        "Java": 82
    }
]
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)
print("Student records saved")