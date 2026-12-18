# Name:Pakalapati Sahithi
# Roll No: 10939
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

"""
Inheritance, method overriding and polymorphism.
Employee (base) -> FullTimeEmployee, PartTimeEmployee, Intern
"""


class Employee:
    """Base class holding common employee details."""

    def __init__(self, emp_id, name, department, base_salary=0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<6}{self.name:<12}{self.department:<12}", end="")


class FullTimeEmployee(Employee):
    """Salary = base + HRA + DA + bonus."""

    def __init__(self, emp_id, name, department, base_salary, hra_percent, da_percent, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):                      # method overriding
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        super().display_info()
        print(f"{'Full-Time':<12}{self.calculate_salary():>12,.2f}")


class PartTimeEmployee(Employee):
    """Salary = hourly rate x hours worked."""

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):                      # method overriding
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"{'Part-Time':<12}{self.calculate_salary():>12,.2f}")


class Intern(Employee):
    """Salary = fixed stipend x attendance factor."""

    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department)
        self.stipend = stipend
        self.attendance_percent = attendance_percent

    def calculate_salary(self):                      # method overriding
        return self.stipend * (self.attendance_percent / 100)

    def display_info(self):
        super().display_info()
        print(f"{'Intern':<12}{self.calculate_salary():>12,.2f}")


def main():
    # One list holding objects of different classes (polymorphism)
    employees = [
        FullTimeEmployee(101, "Ananya", "CSE", 60000, 20, 10, 5000),
        FullTimeEmployee(102, "Ravi", "Maths", 55000, 20, 10, 4000),
        PartTimeEmployee(201, "Meena", "Physics", 500, 80),
        PartTimeEmployee(202, "Kiran", "English", 450, 60),
        Intern(301, "Sahil", "CSE", 12000, 90),
        Intern(302, "Divya", "ECE", 10000, 75),
    ]

    print("=" * 56)
    print(f"{'MONTHLY PAYROLL REPORT':^56}")
    print("=" * 56)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<12}{'Salary':>12}")
    print("-" * 56)

    total = 0
    for emp in employees:
        emp.display_info()                 # the correct version runs for each object
        total += emp.calculate_salary()

    print("-" * 56)
    print(f"{'Total monthly expenditure:':<36}{total:>20,.2f}")
    print("=" * 56)


main()
