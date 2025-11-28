"""
How to add methods?
"""

"""
Requirement:

1. provide method to store company details inside CLASS-OBJECT
2. provide method to get company details which is present inside CLASS-OBJECT
3. provide method to store employee details
4. provide method to get employee details
5. provide method to write company details which is present inside CLASS-OBJECT
    to json file
6. provide method to get company details from json file
7. provide method to get company details from class-object
    and employee-details from instance object and write to json file
8. provide method to get company details and employee details from json file
"""

"""
Decide, inside each method, access to which object is required (class-object/instance-object/no-object)?

CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT 
1. provide method to store company details inside CLASS-OBJECT
2. provide method to get company details which is present inside CLASS-OBJECT

INSTANCE OBJECT: Inside method, We need access to class to INSTANCE-OBJECT 
3. provide method to store employee details inside instance-object
4. provide method to get employee details which is present inside instance-object


CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT 
5. provide method to write company details which is present inside CLASS-OBJECT
    to json file

NO-CLASS-OBJECT and NO-INSTANCE-OBJECT access required inside this method
6. provide method to get company details from json file

# CLASS-OBJECT and INSTANCE-OBJECT: both objects access required inside this method
7. provide method to get company details from class-object
    and employee-details from instance object and write to json file
    
NO-CLASS-OBJECT and NO-INSTANCE-OBJECT access required inside this method
8. provide method to get company details and employee details from json file
"""

"""
In this program, we will implement below 2 functionalities

CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT 
1. provide method to store company details inside CLASS-OBJECT
2. provide method to get company details which is present inside CLASS-OBJECT
"""

print("Writing class 'EmployeeClassVersion1'")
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

# ----------------
# Instance Objects
# ----------------
# - No need create instance objects to access above class methods
# - In both methods, we need to pass only class-object, we are not passing
#   any instance object
################################

print("Store company details and get company details")
print("-"*20)
# ----------------

EmployeeClassVersion1.store_company_details("XYZ Company", "XYZ Location")
# Automatically, Internally, class object that is, EmployeeClassVersion1 is passed to 1st argument in
# method definition that is 'cls'

company_details = EmployeeClassVersion1.get_company_details()
print(company_details)

print("#"*40, end="\n\n")
################################

# ----------------
# @classmethod
# ----------------
# - This is another type of function
# - This function is called, decorator function
# - This function functionalities can be added any other functions
# @classmethod is taking care of passing CLASS-OBJECT only to method
#   even though if we are calling with instance-objects
################################
