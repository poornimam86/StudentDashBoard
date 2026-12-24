

#Creating a file
file = open("student.txt", "a")
file.write("\nSaanvi")
file.write("\n90")
file.close()

print("New student details added")

#reading data from the file
file=open("student.txt","r")
data=file.read()
print(data)
file.close()

#Using with open()

with open("student.txt","r") as file:
    data=file.read()
print(data)

#Using write():  Everthing you get in a single line
file = open("student.txt", "w")
file.write("Welcome to Python")
file.write(" File Handling")
file.close()

#Using writeline() you can see in new line
file = open("student.txt", "w")
file.write("Welcome to Python\n")
file.write("File Handling\n")
file.write("BCA Students")
file.close()
