class Employee:
    def __init__(self,name,id,age,department):
        self.name = name 
        self.id = id
        self.age = age
        self.department = department

    def calculate_salary(self):
        print("Payment for your acount")

class part_time_employee(Employee):
    def __init__(self,name,id,age,department,hourlysalary):
        # Employee.__init__(self,name,id,age,department)
        super().__init__(name,id,age,department)
        self.hourlysalary = hourlysalary

    def calculate_salary(self):
        print("your current payment per hour will be tranferred")    

parttime_employee1 =  part_time_employee("ali",101,45,"cybersecurity",300)  
parttime_employee1.calculate_salary()


