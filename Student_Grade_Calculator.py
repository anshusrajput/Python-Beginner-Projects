print("|----------WELCOME TO STUDENT GRADE CALCULATOR----------|")
print(" ")

name = input("Enter Student Name : ")
print("")

print("Enter Marks :")

sub1 = int(input("Python : "))
sub2 = int(input("Java : "))
sub3 = int(input("Discrete Maths : "))
sub4 = int(input("Computer Ecosystem : "))
sub5 = int(input("Operating System : "))

total_marks = sub1+sub2+sub3+sub4+sub5
percent = (total_marks/500)*100
print("")
print("|----------RESULT----------|")
print("")
print("Student : ", name)
print("Total Marks : ", total_marks,"/ 500 ")
print("Percentage : ", percent)
if(percent>90):
    print("Grade : A")
elif (percent>80):
    print("Grade : B ")
elif(percent>60):
    print("Grade : C ")
elif(percent>40):
    print("Grade : D ")
else:
    print("FAIL") 
if(percent>40):
    print("Result : PASS")
