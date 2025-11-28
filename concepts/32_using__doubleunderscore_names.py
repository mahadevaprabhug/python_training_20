"""
Example on using __names
"""

print("Employee Class Version-1")
print("-"*20)
# ----------------

class Employee:
    def store_name(self, name):
        self.name = name
    def get_name(self):
        return self.name


e1 = Employee()
e1.store_name("emp-1") # e1-> self, emp-1 -> name
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
################################

print("Employee Class Version-2")
print("POLYMORPHISM: Overriding __init__ method which is coming from class. to initialize our objects")
print("-"*20)
# ----------------

class Employee:
    def __init__(self, name):
        self.name = name
    def get_name(self):
        return self.name


e1 = Employee("emp-1")
print("Employee Name:", e1.get_name())

print("#"*40, end="\n\n")
################################

print("Employee Class Version-3")
print("polymorphism: Override get_name method")
print("-"*20)
# ----------------

class Employee:
    def __init__(self, name): #
        self.name = name
    def get_name(self):
        return self.name

class NewEmployee(Employee):
    def get_name(self):
        return "Hello" + self.name
    def get_old_name(self):
        old_name = super().get_name() # internally, super() will pass 'e1' to self
        # OR
        old_name = Employee.get_name(self) # we need to pass object manually if we are calling method using class name
        return old_name


e1 = NewEmployee("emp-1")
print("Employee Name:", e1.get_name())
print("Employee old Name:", e1.get_old_name())

print("#"*40, end="\n\n")
################################


print("Employee Class Version-4")
print("Supporting + operator and len() function")
print("-"*20)
# ----------------

class Employee:

    def __init__(self, name): #
        self.name = name

    def get_name(self):
        return self.name

    def __len__(self):
        return len(self.name)

    def __add__(self, second_object): # self=e1. second_object=e2
        return self.name + second_object.name


e1 = Employee("emp-1")
e2 = Employee("emp-2")

print("Employee 1 Name:", e1.get_name()) # e1-> self
print("Employee 2 Name:", e2.get_name(), end="\n\n")  # e2 -> self

print("Length of Employee 1 Name:", len(e1))  # internally it call __len__(e1)
print("Length of Employee 2 Name:", len(e2), end="\n\n")  # internally it call __len__(e1)

concatinated_names = e1 + e2 #Internally + calls,  __add__(e1, e2) # self=e1, o
print("concatinated_names:", concatinated_names)

print("#"*40, end="\n\n")
################################
