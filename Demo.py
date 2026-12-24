
NumberofStudents = int(input("Enter the number of students:"))

student = []

for i in range(NumberofStudents):

    studentid = int(input("Enter the student ID:"))
    studentname = input("Enter the student name:")

    sub1 = input("Enter the sub 1:")
    sub2 = input("Enter the sub 2:")

    HrsforSub1 = int(input("Enter the Hours For Sub 1:"))
    HrsforSub2 = int(input("Enter the Hours For Sub 2:"))

    total = HrsforSub1 + HrsforSub2
    avag = total / 2

    # Creating a dictionary for one student
    student_record = {}

    student_record["studentid"] = studentid
    student_record["studentname"] = studentname
    student_record["sub1"] = sub1
    student_record["sub2"] = sub2
    student_record["HrsforSub1"] = HrsforSub1
    student_record["HrsforSub2"] = HrsforSub2
    student_record["total"] = total
    student_record["average"] = avag

    # Adding dictionary to the main list
    student.append(student_record)


# Displaying all student records
print("\n========== STUDENT RECORDS ==========")

for s in student:

    print("Student ID:", s["studentid"])
    print("Student Name:", s["studentname"])
    print("Subject 1:", s["sub1"])
    print("Subject 2:", s["sub2"])
    print("Hours for Subject 1:", s["HrsforSub1"])
    print("Hours for Subject 2:", s["HrsforSub2"])
    print("Total Hours:", s["total"])
    print("Average Hours:", s["average"])

    print("--------------------------------")
