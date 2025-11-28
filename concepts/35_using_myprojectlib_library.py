"""
PACKAGES: If we are developing more module files then
we can keep/organize in folders and subfolders.
These folders and subfolders are called PACKAGES or PYTHON-LIBRARY
"""

print("1-way is using 'import-statement'")
print("-"*20)
# ----------------

import myprojectlib.db.mymodule

print("Course:", myprojectlib.db.mymodule.course)

add_result = myprojectlib.db.mymodule.add(1, 2)
print("add_result:", add_result)

e1 = myprojectlib.db.mymodule.Employee("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################

print("2-way is using 'from-import-statement'")
print("-"*20)
# ----------------

from myprojectlib.db.mymodule import course, add, Employee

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

import myprojectlib.db.mymodule as mm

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

from myprojectlib.db.mymodule import course as c, add as a, Employee as E

print("Course:", c)

add_result = a(1, 2)
print("add_result:", add_result)

e1 = E("emp-1", 20000)
print("Employee 1 details:", e1.get_employee_details())

print("#"*40, end="\n\n")
################################
