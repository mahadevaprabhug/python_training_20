"""
In this program, we are accessing variables, functions and classes
present in mymodule.py library

2 ways to access variables, functions and classes present in mymodule.py library
1-way is using 'import-statement'
2-way is using 'from-import-statement'
"""
print("1-way is using 'import-statement'")
print("-"*20)
# ----------------

import mymodule

print("Course:", mymodule.course)

add_result = mymodule.add(1, 2)
print("add_result:", add_result)

e1 = mymodule.Employee("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################

print("2-way is using 'from-import-statement'")
print("-"*20)
# ----------------

from mymodule import course, add, Employee

print("Course:", course)

add_result = add(1, 2)
print("add_result:", add_result)

e1 = Employee("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################

print("WITH SHORT NAME: 1-way is using 'import-statement'")
print("-"*20)
# ----------------

import mymodule as mm

print("Course:", mm.course)

add_result = mm.add(1, 2)
print("add_result:", add_result)

e1 = mm.Employee("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################

print("WITH SHORT NAME: 2-way is using 'from-import-statement'")
print("-"*20)
# ----------------

from mymodule import course as c, add as a, Employee as E

print("Course:", c)

add_result = a(1, 2)
print("add_result:", add_result)

e1 = E("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################
