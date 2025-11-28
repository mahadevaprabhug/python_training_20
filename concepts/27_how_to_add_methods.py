"""
In this program, we will try 2 things

1. we will implement below methods
        INSTANCE OBJECT: Inside method, We need access to class to INSTANCE-OBJECT
        3. provide method to store employee details inside instance-object
        4. provide method to get employee details which is present inside instance-object

2. INHERITANCE: Instead of adding new methods to 'EmployeeClassVersion1',
    we will extend 'EmployeeClassVersion1' and create new class 'EmployeeClassVersion2'
    So that, all the functionalities present in 'EmployeeClassVersion1' will automatically
    'comes to 'EmployeeClassVersion2'

"""

print("'EmployeeClassVersion1':")
print("-"*20)
# ----------------

class EmployeeClassVersion1:
    """
    # CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT
    # 1. provide method to store company details inside CLASS-OBJECT
    # 2. provide method to get company details which is present inside CLASS-OBJECT
    """

    # 1. provide method to store company details inside CLASS-OBJECT
    @classmethod
    def store_company_details(cls, company_name, company_location):
        cls.company_name = company_name
        cls.company_location = company_location

    # 2. provide method to get company details which is present inside CLASS-OBJECT
    @classmethod
    def get_company_details(cls):
        company_details = {"company_name": cls.company_name, "company_location": cls.company_location}
        return company_details

print("#"*40, end="\n\n")
################################

print("Writing class 'EmployeeClassVersion2' extending 'EmployeeClassVersion1'")
print("-"*20)
# ----------------

# EmployeeClassVersion2 is subclass/child-class
# EmployeeClassVersion1 is superclass/parent-class
class EmployeeClassVersion2(EmployeeClassVersion1):
    """
            INSTANCE OBJECT: Inside method, We need access to class to INSTANCE-OBJECT
        3. provide method to store employee details inside instance-object
        4. provide method to get employee details which is present inside instance-object
    """
    def store_employee_details(self, name, email, phone=None):
        self.name = name
        self.email = email
        self.phone = phone

    def get_employee_details(self):
        employee_details = {"name": self.name, "email": self.email, "phone": self.phone}
        return employee_details

print("#"*40, end="\n\n")
################################

print("Store company details and get company details")
print("-"*20)
# ----------------

EmployeeClassVersion2.store_company_details("XYZ Company", "XYZ Location")
# Automatically, Internally, class object that is, EmployeeClassVersion1 is passed to 1st argument in
# method definition that is 'cls'

company_details = EmployeeClassVersion2.get_company_details()
print(company_details)

print("#"*40, end="\n\n")
################################

print("Create 2 objects to store 2 employee details")
print("-"*20)
# ----------------

e1 = EmployeeClassVersion2()
e2 = EmployeeClassVersion2()

print("#"*40, end="\n\n")
################################


print("Store employee details")
print("-"*20)
# ----------------

e1.store_employee_details("emp-1", "emp-1@somemail.com")
# Internally, object 'e1' will be passed to self

e2.store_employee_details("emp-2", "emp-2@someemail.com", 123456)
# Internally, object 'e2' will be passed to self

print("#"*40, end="\n\n")
################################

print("Get employee details")
print("-"*20)
# ----------------

print("Employee 1 Details:", e1.get_employee_details())
# Internally, object 'e1' will be passed to self

print("Employee 2 Details:", e2.get_employee_details())
# Internally, object 'e1' will be passed to self

print("#"*40, end="\n\n")
################################
