# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 3
# Question Number: 3.2

class Employee:
    def __init__(self,emp_id,name,department,base_salary):
        self.emp_id,self.name,self.department,self.base_salary=emp_id,name,department,base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self):
        print(f"{self.emp_id:5} {self.name:15} {self.department:12} {type(self).__name__:20} {self.calculate_salary():10.2f}")
class FullTimeEmployee(Employee):
    def __init__(self,*args,hra,da,bonus):
        super().__init__(*args); self.hra,self.da,self.bonus=hra,da,bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,*args,hourly_rate,hours):
        super().__init__(*args); self.hourly_rate,self.hours=hourly_rate,hours
    def calculate_salary(self): return self.hourly_rate*self.hours
class Intern(Employee):
    def __init__(self,*args,attendance):
        super().__init__(*args); self.attendance=attendance
    def calculate_salary(self): return self.base_salary*self.attendance
employees=[FullTimeEmployee("E01","Asha","CSE",40000,hra=8000,da=4000,bonus=2000),PartTimeEmployee("E02","Ravi","Math",0,hourly_rate=500,hours=60),Intern("E03","Neha","IT",12000,attendance=0.9)]
print("MONTHLY PAYROLL")
for employee in employees: employee.display_info()
print(f"Total expenditure: {sum(e.calculate_salary() for e in employees):.2f}")
