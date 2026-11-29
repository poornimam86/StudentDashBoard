
# Student Study Pattern Tracker

print("================================")
print("     STUDENT DASHBOARD")
print("================================")

# Accepting number of students

NumberofStudents = int(input("Enter number of students: "))
students = []
# Applying for loop
for i in range(NumberofStudents):
    print("\n===== STUDENT", i+1, "DETAILS =====")
    # Reading Student Information
    Studentid = int(input("Enter Student ID: "))
    Studentname = input("Enter your name: ")
    Subject1 = input("Enter your subject1: ")
    Subject2 = input("Enter your subject2: ")
    Subject3 = input("Enter your subject3: ")

    NumofHrspersubject1 = int(input("Enter hours for subject1: "))
    NumofHrspersubject2 = int(input("Enter hours for subject2: "))
    NumofHrspersubject3 = int(input("Enter hours for subject3: "))
    Date = input("Enter your date: ")
    """print("Student ID:", Studentid)
    print("Student Name:", Studentname)
    print("Subject 1:", Subject1)
    print("Subject 2:", Subject2)
    print("Subject 3:", Subject3)

    print("Hours for Subject 1:", NumofHrspersubject1)
    print("Hours for Subject 2:", NumofHrspersubject2)
    print("Hours for Subject 3:", NumofHrspersubject3)
    print("Date:", Date)"""

    # Calculating Total and Average Hours

    total_hours = (NumofHrspersubject1 +
                   NumofHrspersubject2 +
                   NumofHrspersubject3)

    average_hours = total_hours / 3

    # Displaying Student Information

    #print("\n===== STUDENT REPORT =====")

    '''print("Student ID:", Studentid)
    print("Student Name:", Studentname)
    print("Subject 1:", Subject1)
    print("Subject 2:", Subject2)
    print("Subject 3:", Subject3)

    print("Hours for Subject 1:", NumofHrspersubject1)
    print("Hours for Subject 2:", NumofHrspersubject2)
    print("Hours for Subject 3:", NumofHrspersubject3)

    print("Date:", Date)
    print("Total hours:", total_hours)
    print("Average hours:", average_hours)'''

    # Applying Conditional Statements

    if total_hours >= 9:
        print("You are maintaining a good study schedule!")
    else:
        print("You have to increase the number of study hours!")
        # Creating a list for one student

        '''student = [
            Studentid,
            Studentname,
            Subject1,
            Subject2,
            Subject3,
            NumofHrspersubject1,
            NumofHrspersubject2,
            NumofHrspersubject3,
            Date,
            total_hours,
            average_hours,

        ]'''
        # DICTIONARY CREATION
        student = {
            "student_id": Studentid,
            "student_name": Studentname,
            "subject1": Subject1,
            "subject2": Subject2,
            "subject3": Subject3,
            "hours1": NumofHrspersubject1,
            "hours2": NumofHrspersubject2,
            "hours3": NumofHrspersubject3,
            "date": Date,
            "total_hours": total_hours,
            "average_hours": average_hours,

        }
        # Adding student record to the main list

        students.append(student)

    # Displaying all student records

    print("\n================================")
    print("       ALL STUDENT RECORDS")
    print("================================")

    for student in students:
        print("\n------------------------------")

        """print("Student ID:", student[0])
        print("Student Name:", student[1])

        print("Subject 1:", student[2])
        print("Subject 2:", student[3])
        print("Subject 3:", student[4])

        print("Hours for Subject 1:", student[5])
        print("Hours for Subject 2:", student[6])
        print("Hours for Subject 3:", student[7])

        print("Date:", student[8])

        print("Total Study Hours:", student[9])
        print("Average Study Hours:", student[10])
"""
        print("Student ID:", student["student_id"])
        print("Student Name:", student["student_name"])
        print("Subject 1:", student["subject1"])
        print("Subject 2:", student["subject2"])
        print("Subject 3:", student["subject3"])

        print("Total Study Hours:", student["total_hours"])
        print("Average Study Hours:", student["average_hours"])



print("\nAll student records processed successfully!")

print("Welcome to Student Study Pattern Tracker")
print("Dashboard project completed successfully!")
