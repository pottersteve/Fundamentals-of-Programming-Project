from datetime import datetime, timedelta
import csv
import random

#the basic structure
def Menu():
    while True:
        print("You may select one of the following:")
        print("1) Add student")
        print("2) Search students")
        print("3) Search course")
        print("4) Add course completion")
        print("5) Show student's record")
        print("0) Exit")
        print("What is your selection? ")
        choice = int(input())

        if choice == 1:
            AddStudent()
        elif choice == 2:
            SearchStudents()
        elif choice == 3:
            SearchCourses()
        elif choice == 4:
            AddCourseCompletion()
        elif choice == 5:
            ShowStudentRecord()
        elif choice == 0:
            return 0
        else:
            print("Invalid choice, try again.")

def OpenCoursesFile():
    #file_courses = open(r'C:\Users\natas\Desktop\uni\FoP\project\courses.txt', 'r')
    file_courses = open('courses.txt', 'r')
    return file_courses

def OpenStudentsFile_write():
    #file_students_write = open(r'C:\Users\natas\Desktop\uni\FoP\project\students.txt', 'a')
    file_students_write = open('students.txt', 'a')
    return file_students_write

def OpenStudentsFile_read(): 
    #file_students_read  = open(r'C:\Users\natas\Desktop\uni\FoP\project\students.txt', 'r')
    file_students_read = open('students.txt', 'r')
    return file_students_read

def OpenPassedFile_write():
    #file_passed_write = open(r'C:\Users\natas\Desktop\uni\FoP\project\passed.txt', 'w')
    file_passed_write = open('passed.txt', 'w')
    return file_passed_write

def OpenPassedFile_append():
    #file_passed_write = open(r'C:\Users\natas\Desktop\uni\FoP\project\passed.txt', 'a')
    file_passed_write = open('passed.txt', 'a')
    return file_passed_write

def OpenPassedFile_read():
    #file_passed_read  = open(r'C:\Users\natas\Desktop\uni\FoP\project\passed.txt', 'r')
    file_passed_read = open('passed.txt', 'r')
    return file_passed_read
    

#choice 1
def CheckName(name):
    if name.isalpha() and name[0].isupper() and len(name) > 0:
        return True
    return False
def CheckMiddleName(name): 
    if name == "":
        return True
    if name.isalpha() and name[0].isupper():
        return True
    return False

def GetMajor():
    print("Select student's major:\nCE: Computational Engineering\nEE: Electrical Engineering\nET: Energy Technology\nME: Mechanical Engineering\nSE: Software Engineering\n")
    major = ""
    majors = ["CE", "EE", "ET", "ME", "SE"]
    while True:
        major = input("What is your selection? \n")
        if major in majors:
            return major
        else:
            print("Invalid major, please try again.")

def RandomID():
    file_students_read = OpenStudentsFile_read()
    ids = []
    for student in file_students_read:
        ids.append(student.split(",")[0])
    file_students_read.close()
    while True:
        ID = random.randrange(10000, 99999)
        if str(ID) not in ids:
            return ID

def AddStudent():
    firstName = ""
    lastName  = ""
    middleName = ""
    while CheckName(firstName) == False:
        firstName = input("Enter the first name of the student (only letters and starts with capital): \n")
    while CheckName(lastName) == False:
        lastName  = input("Enter the last name of the student (only letters and starts with capital): \n")
    middleName = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student (only letters and starts with capital): \n")
    while not CheckMiddleName(middleName):
        middleName = input("Enter the middle name (just press enter and leave it blank if no middle name) of the student (only letters and starts with capital): \n")

    major = GetMajor()

    email = f"{firstName.lower()}.{lastName.lower()}@lut.fi"
    
    ID = RandomID()

    file_students_write = OpenStudentsFile_write()
    file_students_write.write(f"{ID},{lastName},{firstName},{middleName},{email},{datetime.now().year},{major}\n")
    file_students_write.close()

    print("Student added successfully!")

#choice 2
def CheckSearchString(searchString):
    if len(searchString) >= 3:
        return True
    return False

def SearchStudents():
    file_students_read = OpenStudentsFile_read()

    searchingStudent = ""
    thereIsStudent = False
    while CheckSearchString(searchingStudent) == False:
        searchingStudent = input("Give at least 3 characters of th students first, middle or last name: \n")
    for student in file_students_read:
        if searchingStudent in student:
            details = student.split(",")
            print(f"ID: {details[0]}, {details[1]}, {details[2]} {details[3]}")
            thereIsStudent = True
    if thereIsStudent == False:
        print("No matching students.")

    file_students_read.close()

#choice 3
def SearchCourses():
    file_courses = OpenCoursesFile()

    searchingCourse = ""
    noCourse = True
    while CheckSearchString(searchingCourse) == False:
        searchingCourse = input("Give at least 3 characters of the namae of the course or the teacher: \n")
    for course in file_courses:
        if searchingCourse.lower() in course.lower(): #for some reason, this is case-sensitive, but the student one isnt
            details = course.split(",")
            lenght = len(details)
            print(f"ID: {details[0]}, Name: {details[1]}, Teachers:", end=" ")
            for i in range(3, lenght):
                if i < lenght - 1:
                    print(details[i], end=", ")
                else:
                    print(details[i])
            noCourse = False
    if noCourse:
        print("No matching courses.")

    file_courses.close()

#choice 4
def CheckCourseID(file_courses):
    ID = input("Give the course ID: \n")
    for course in file_courses:
        details = course.split(",")
        if ID == details[0]:
            file_courses.close()
            return ID
    return CheckCourseID(file_courses)

def CheckStudentID(file_students_read):
    ID = input("Give the student ID: \n")
    for student in file_students_read:
        details = student.split(",")
        if ID == details[0]:
            return ID  
    print("Student not found.")       
    return CheckStudentID(file_students_read)
    
def GetDate():
    while True:
        inputTime = input("Enter a date (YYYY-MM-DD): \n")
        format = "%Y-%m-%d"
        
        try:
            inputDate = datetime.strptime(inputTime, format)
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD. Try again.")
            continue
        
        if inputDate > datetime.now():
            print("Input date is later than today. Try again!")
            continue

        if inputDate < datetime.now() - timedelta(days=30):
            print("Input date is older than 30 days. Contact \"opinto\".")
            
        return inputTime
    
def GradeNeedsChange(row, course, student):
    if course == row[0] and student == row[1]:
        return True
    return False

def DeleteOldGrade(course, student, grade):
    file_passed_read = OpenPassedFile_read()
    updated_dict = []
    dic = csv.reader(file_passed_read)
    found = False
    
    for row in dic:
        if GradeNeedsChange(row, course, student) == True:
            if grade < int(row[3]):
                print("Grade cannot be smaller.")
                file_passed_read.close()
                return False
            
            found = True
            row[2] = GetDate()
            row[3] = str(grade)
    
        updated_dict.append(row)

    file_passed_read.close()
    
    if found:
        file_passed_write = OpenPassedFile_write()
        file_passed_append = OpenPassedFile_append()

        for row in updated_dict:
            file_passed_append.write(row[0]+","+row[1]+","+row[2]+","+row[3]+"\n")

        file_passed_read.close()
        file_passed_write.close()
        file_passed_append.close()

        return True
    else:
        return False

def AddCourseCompletion():
    file_students_read = OpenStudentsFile_read()
    file_courses = OpenCoursesFile()
    file_passed_append = OpenPassedFile_append()

    grade = 0
    course = CheckCourseID(file_courses)
    student = CheckStudentID(file_students_read)

    while grade < 1 or grade > 5:
        grade = int(input("Enter the grade (1-5): \n"))

    if DeleteOldGrade(course, student, grade) == False:

        date = GetDate()
        
        file_passed_append.write(f"{course},{student},{date},{grade}")

    file_students_read.close()
    file_courses.close()
    file_passed_append.close()    

#choice 5
def ShowStudentRecord():
    file_students_read = OpenStudentsFile_read()
    file_passed_read = OpenPassedFile_read()
    file_courses = OpenCoursesFile()

    credits = 0
    average = 0

    student = CheckStudentID(file_students_read)
    for row in file_students_read:
        detailsStudent = row.split(",")
    
    print(f"Student ID: {detailsStudent[0]}")
    print(f"Name: {detailsStudent[1]}, {detailsStudent[2]} {detailsStudent[3]}")
    print(f"Starting year: {detailsStudent[5]}")
    print(f"Major: {detailsStudent[6]}")
    print(f"Email: {detailsStudent[4]}")

    print("Passeed courses:")

    passedCourses = []
    for row in file_passed_read:
        detailsPassed = row.split(",")
        if detailsPassed[1] == student:
            passedCourses.append(detailsPassed[0])
            average = float((average + int(detailsPassed[3]))/2)

    average = round(average, 2)

    for row in file_courses:
        detailsCourse = row.split(",")
        teacherLlist = []
        if len(detailsCourse) > 3:
            for i in range(3, len(detailsCourse)):
                teacherLlist.append([detailsCourse[i]])
        if detailsCourse[0] in passedCourses:
            credits += int(detailsCourse[2])
            print(f"Course ID: {detailsCourse[0]}, Name: {detailsCourse[1]}, Credits: {detailsCourse[2]}")
            print(f"Date: {detailsPassed[2]}, Teacher(s): {teacherLlist}, Grade: {detailsPassed[3]}")

    print(f"Total credits: {credits}, average grade: {average}")

    file_students_read.close()
    file_passed_read.close()
    file_courses.close()


Menu()