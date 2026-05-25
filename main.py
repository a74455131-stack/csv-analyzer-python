# with open('class.csv',"r") as f:
#           data=f.read()
#           print(data)
#creating outside will help us to save this for future
students=[]
with open('class.csv',"r") as f:
    data=f.readlines()
    for line in data:
        line=line.strip()
        values=line.split(",")
        students.append(values)
students=students[1:]
#converting 1 and 2 col into integer 
for student in students:
    student[1]=int(student[1])
    student[2]=int(student[2])

#for viewing all students
def view_students(students):
    for student in students:
        print(student)

#average marks of class
def average_marks(students):
    if len(students)==0:
        print("NO student in csv!!")
        return
    count_marks=0
    for student in students:
        count_marks+=student[1]
    print(f"Average marks: {count_marks/len(students)}")

#find topper
def find_topper(students):
    if len(students)==0:
        print("NO student in csv!!")
        return
    topper=students[0][0]
    highest=students[0][1]
    for student in students:
        marks=student[1]
        if marks > highest:
            highest=marks
            topper=student[0]
    print("topper:"+topper)
    print(f"topper marks:{highest}")

#find student
def find_student(students):
    std=input()
    t=0
    for student in students:
        if std.lower()==student[0].lower():
            print(f"Student details:\nName:{student[0]}\nMarks:{student[1]}\nAge:{student[2]}")
            t=1
            break
    if t==0:
        print("Student not found")

#count student
def count_students(students):
    print(f"No of students:{len(students)}")

c=True
while c:
    print("Enter corresponding no to start operation")
    print("1.View all students")
    print("2.Average marks")
    print("3.Find topper")
    print("4.Find student")
    print("5.Count students")
    print("6.Exit")
    try:
        a=int(input("Enter option:"))
    except:
        print("Enter only valid integers")
        continue
    if a==1:
        view_students(students)
    elif a==2:
        average_marks(students)
    elif a==3:
        find_topper(students)
    elif a==4:
        find_student(students)
    elif a==5:
        count_students(students)
    elif a==6:
        print("Good Bye")
        c=False
    else:
        print("Enter correct number!!!")
        

