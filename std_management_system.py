class StudentDatabase:
    student_list=[]
    @classmethod

    def add_student(cls,student):
        cls.student_list.append(student)

class Student:
    def __init__(self,student_id,name,department,is_enrolled=False):
        self._student_id = student_id
        self._name = name
        self._department = department
        self._is_enrolled = is_enrolled

        StudentDatabase.add_student(self)

    def get_student_id(self):
        return self._student_id

    def enroll_student(self):
        if self._is_enrolled:
            print(f"Error: {self._name} is already enrolled. ")
        else:
            self._is_enrolled = True
            print(f"{self._name}has been successfully enrolled. ")

    def drop_student(self):
        if not self._is_enrolled:
            print(f"Error:{self._name} is not currently enrolled. ")
        else:
            self._is_enrolled = False
            print(f"{self._name} has been dropped from enrollment. ")

    def view_student_info(self):
        status = "Enrolled" if self._is_enrolled else "Not enrolled"
        print(f"Student ID: {self._student_id}")
        print(f"Name: {self._name}")
        print(f"Department: {self._department}")
        print(f"Status: {status}\n")

S1 = Student("101","Rahi","CSE",True)
S2 = Student("102","Elias","EEE",False)
S3 = Student("103","Hossain","BBA",True)

while True:
    print("\n ** Student Management System **")
    print("1. View All Student ")
    print("2. Enroll Student ")
    print("3. Drop Student ")
    print("4. Exit ")

    choice = input("Enter your choice: ")

    if choice == "1":
        if not StudentDatabase.student_list:
            print("No Student found. ")
        else:
            for student in StudentDatabase.student_list:
                student.view_student_info()
    elif choice == "2":
        student_id = input("Enter student ID: ")
        found = False

        for student in StudentDatabase.student_list:
            if student.get_student_id() == student_id:
                student.enroll_student()
                found = True
                break
        if not found:
            print("Error: Invalid Student ID. ")
    elif choice == "3":
        student_id = input("Enter student id: ")
        found = False

        for student in StudentDatabase.student_list:
            if student.get_student_id() == student_id:
                student.drop_student()
                found = True
                break
        if not found:
            print("Error: Invalid student id. ")
    elif choice == "4":
        print("Exiting Program... ")
        break
    else:
        print("Invalid choice.Please try again. ")                                    

        


