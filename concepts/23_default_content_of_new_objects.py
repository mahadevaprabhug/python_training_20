"""
We will check in each new object which we created, are there any DATA or METHODS present?
"""

print("Writing our own class")
print("-"*20)
# ----------------

class Employee:
    pass

print("#"*40, end="\n\n")
################################

print("Creating 2 objects")
print("-"*20)
# ----------------

e1 = Employee()
e2 = Employee()

print("#"*40, end="\n\n")
################################

# ----------------
# Total we have 3 objects
# ----------------
# CLASS OBJECT:
#       - In the name of class 'Employee', one object is automatically getting created
#       - Inside this class object 'Employee', all the methods will be stored
#       - We can also make use this class object 'Employee'
#           to keep DATA which is common for all instance object.
# INSTANCE OBJECTS: Which we are creating, that is, e1 & e2
################################

print("DATA present in each new object")
print("-"*20)
# ----------------

print("DATA present in new class-object 'Employee':", Employee)
print("DATA present in new instance-object 'e1':", e1)
print("DATA present in new instance-object 'e2':", e2)

print("#"*40, end="\n\n")
################################

print("METHODS present in each new object")
print("-"*20)
# ----------------

print("METHODS present in new class-object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present in new instance-object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present in new instance-object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
################################

