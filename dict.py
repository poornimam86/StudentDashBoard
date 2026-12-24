
# Student Study Pattern Tracker

print("================================")
print("       STUDENT DASHBOARD")
print("================================")

# Accepting number of students
NumberofStudents = int(input("Enter number of students: "))

# Creating an empty list to store all student records
StudentList = []

# Accepting student details
for i in range(NumberofStudents):

    print("\nEnter details of Student", i + 1)

    StudentID = int(input("Enter Student ID: "))
    StudentName = input("Enter Student Name: ")

    Subject1 = input("Enter Subject 1: ")
    Subject2 = input("Enter Subject 2: ")
    Subject3 = input("Enter Subject 3: ")

    Hours1 = int(input("Enter study hours for " + Subject1 + ": "))
    Hours2 = int(input("Enter study hours for " + Subject2 + ": "))
    Hours3 = int(input("Enter study hours for " + Subject3 + ": "))

    # Calculating total and average hours
    TotalHours = Hours1 + Hours2 + Hours3
    AverageHours = TotalHours / 3

    # Checking study schedule
    if TotalHours >= 9:
        Status = "Good Study Schedule"
    else:
        Status = "Increase Study Hours"

    # Creating dictionary for one student
    Student = {
        "StudentID": StudentID,
        "StudentName": StudentName,
        "Subject1": Subject1,
        "Subject2": Subject2,
        "Subject3": Subject3,
        "Hours1": Hours1,
        "Hours2": Hours2,
        "Hours3": Hours3,
        "TotalHours": TotalHours,
        "AverageHours": AverageHours,
        "Status": Status
    }

    # Adding dictionary to list
    StudentList.append(Student)


# Displaying all student records
print("\n================================")
print("       ALL STUDENT RECORDS")
print("================================")

for Student in StudentList:

    print("\nStudent ID:", Student["StudentID"])
    print("Student Name:", Student["StudentName"])

    print("Subject 1:", Student["Subject1"])
    print("Study Hours:", Student["Hours1"])

    print("Subject 2:", Student["Subject2"])
    print("Study Hours:", Student["Hours2"])

    print("Subject 3:", Student["Subject3"])
    print("Study Hours:", Student["Hours3"])

    print("Total Study Hours:", Student["TotalHours"])
    print("Average Study Hours:", Student["AverageHours"])

    print("Study Status:", Student["Status"])

    print("--------------------------------")
