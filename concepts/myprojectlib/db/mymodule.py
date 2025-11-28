"""
In this file, we are keeping
- all variables
- all functions'
- all classes
which we are planning to use in other programs

This file is also called as PYTHON-MODULE or PYTHON-LIBRARY
"""

course = "Python"

def add(a,b):
    return a+b

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def get_employee_details(self):
        details = {"Name":self.name,"Salary":self.salary}
        return details
