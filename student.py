class StudentDatabase:
    student_list = []
    @classmethod
    def add_student(cls,st1):
        cls.student_list.append(st1)
#Two
class Student:
    def __init__(self,student_id,name,department,is_enrolled):
        self.__student_id = student_id #private 
        self.__name = name  #private
        self._department = department  #protected
        self._is_enrolled = is_enrolled #protected
    #fourth
    def enroll_student(self):
        if self._is_enrolled == False:
            self._is_enrolled = True
        else:
            pass 
    #Fifth
    def drop_student(self):
        if not self._is_enrolled:
            pass
        else:
            self._is_enrolled = False 
    #Sixth
    def view_student_info(self):
        return f'ID is :{self.__student_id},Name :{self.__name},Department:{self._department},Enrollment-Status:{self._is_enrolled}.'
    #Nineth.
    def get_id(self):
        return self.__student_id
    def get_name(self):
        return self.__name 
    def get_department(self):
        return self._department
    def get_enrolled(self):
        return self._is_enrolled

#Third
nassi = Student(111,"Nassi Hojja",'Biology',True)
StudentDatabase.add_student(nassi) 

kassi = Student(233,"Kassi Kesa",'Anthropology',False)
StudentDatabase.add_student(kassi)

#Fourth
nassi.enroll_student()
kassi.enroll_student()

#Fifth

#Sixth
print(nassi.view_student_info())
print(kassi.view_student_info())

#Seventh
print("This is a Menu for Student:")
print('1.View all Student')
print('2.Enroll Student')
print('3.Drop Student')
print('4.Exit')

press = input("Which menu : ")

if press == '1':
    for student in StudentDatabase.student_list:
        print(student.view_student_info())
elif press =='2':
    for student in StudentDatabase.student_list:
        print(student.enroll_student())
elif press == '3':
    for student in StudentDatabase.student_list:
        print(student.drop_student())
else:
    print("Exit Menu")

#Eighth ->Error Handling.

#Nineth -> Use of private and protected attribute and access them with getter method.
# Because they are not directly accessible.
