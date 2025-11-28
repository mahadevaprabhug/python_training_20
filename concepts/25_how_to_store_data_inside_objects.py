"""
How to store data inside objects
"""

"""
We want to store below data

1. company name
2. company location
3. employee name
4. employee email
5. employee phone number which is optional
"""

"""
Decide which object(class-object/instance-object) to use to store below data

Store below data in CLASS-OBJECT
1. company name
2. company location

Store below data in INSTANCE-OBJECT
3. employee name
4. employee email
5. employee phone number which is optional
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

print("Storing DATA inside CLASS-OBJECT")
print("-"*20)
# ----------------

# 1. company name
Employee.company_name = "XYZ Company"
# Inside object 'Employee', it will create new variable called 'company_name' and store the value

# 2. company location
Employee.company_location = "XYZ Location"
# Inside object 'Employee', it will create another new variable called 'company_location' and store the value

# SO, inside class-object 'Employee', we have 2 variables 1) company_name 2) company_location

print("#"*40, end="\n\n")
################################

print("Storing Employee 1 DATA inside INSTANCE-OBJECT 'e1'")
print("-"*20)
# ----------------

# 3. employee name
e1.name = "emp-1"

# 4. employee email
e1.email = "emp-1@someemail.com"

# 5. employee phone number which is optional

# SO, inside instance-object 'e1', we have 2 variables 1) name 2) email

print("#"*40, end="\n\n")
################################

print("Storing Employee 2 DATA inside INSTANCE-OBJECT 'e2'")
print("-"*20)
# ----------------

# 3. employee name
e2.name = "emp-2"

# 4. employee email
e2.email = "emp-2@someemail.com"

# 5. employee phone number which is optional
e2.phone_number = "123456"

# SO, inside instance-object 'e2', we have 3 variables 1) name 2) email 3) phone_number

print("#"*40, end="\n\n")
################################

print("Access values from class-object 'Employee'")
print("-"*20)
# ----------------

print("Company name:", Employee.company_name)
print("Company location:", Employee.company_location)

print("#"*40, end="\n\n")
################################


print("Access values from instance-object 'e1'")
print("-"*20)
# ----------------

print("Employee name:", e1.name)
print("Employee email:", e1.email)

print("#"*40, end="\n\n")
################################


print("Access values from instance-object 'e2'")
print("-"*20)
# ----------------

print("Employee name:", e2.name)
print("Employee email:", e2.email)
print("Employee phone number:", e2.phone_number)

print("#"*40, end="\n\n")
################################
