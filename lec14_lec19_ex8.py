# 8. Employee Management System (Dictionaries + Inheritance)
# Task: Manage employees with inheritance.
# Input:
# employees = {"Alice": {"role": "Manager", "base_salary": 5000}, "Bob": {"role": "Developer",
# "base_salary": 4000}}
# Expected Output:
# Alice Salary: 7000
# Bob Salary: 4800

class Employee:
    def __init__(self,name,base_salary):
        self.name = name
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary
    
class Manager(Employee):
    def calculate_salary(self):
        return self.base_salary + 2000
    
class Developer(Employee):
    def calculate_salary(self):
        return self.base_salary + 800

if __name__ == "__main__":

    employees = {"Alice": {"role": "Manager", "base_salary": 5000}, "Bob": {"role": "Developer",
                 "base_salary": 4000}}
    
    for name,info in employees.items():
            role = info["role"]
            salary = info["base_salary"]

            if role == "Manager":
                emp = Manager(name, salary)
            elif role== "Developer":
                emp = Developer(name, salary)
            else:
                emp = Employee(name, salary)

            print(name," Salary: ", emp.calculate_salary())