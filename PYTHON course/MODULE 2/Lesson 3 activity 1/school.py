class Student:
    school_name ="xyz"
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade
    def Getage(self):
        print(self.age)
    def Getname(self):
        print(self.name)

Student1 = Student("Dan",15,10)
Student2 = Student("Paul",15,10) 
Student1.Getage()  
Student2.Getname()  
print(Student1.school_name)
print(Student2.school_name)


