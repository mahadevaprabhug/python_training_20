"""
In this program, we will try 2 things

1. we will implement below methods

    CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT
    5. provide method to write company details which is present inside CLASS-OBJECT
        to json file

    NO-CLASS-OBJECT and NO-INSTANCE-OBJECT access required inside this method
    6. provide method to get company details from json file


2. INHERITANCE: Instead of adding new methods to 'EmployeeClassVersion2',
    we will extend 'EmployeeClassVersion2' and create new class 'EmployeeClassVersion3'
    So that, all the functionalities present in 'EmployeeClassVersion1', 'EmployeeClassVersion2' will automatically
    'comes to 'EmployeeClassVersion3'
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

print("'EmployeeClassVersion2' extending 'EmployeeClassVersion1'")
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

print("Writing class 'EmployeeClassVersion3' extending 'EmployeeClassVersion2'")
print("-"*20)
# ----------------

# EmployeeClassVersion3 is subclass/child-class
# EmployeeClassVersion2 is superclass/parent-class
class EmployeeClassVersion3(EmployeeClassVersion2):
    """
        CLASS OBJECT: Inside method, We need access to class to CLASS-OBJECT
        5. provide method to write company details which is present inside CLASS-OBJECT
            to json file

        NO-CLASS-OBJECT and NO-INSTANCE-OBJECT access required inside this method
        6. provide method to get company details from json file
    """
    @classmethod
    def write_company_details_to_json(cls, out_json_filepath):
        # Get company data
        company_data = cls.get_company_details()

        # Write to json file
        import json
        my_json_file_handle = open(file=out_json_filepath, mode="w")
        json.dump(company_data, my_json_file_handle) # dump is write function
        my_json_file_handle.close()

    #         NO-CLASS-OBJECT and NO-INSTANCE-OBJECT access required inside this method
    #         6. provide method to get company details from json file
    @staticmethod # This will take care of NOT passing any-object(class/instance) object to below method
    def get_company_details_from_json_file(json_file_path):
        my_json_file_handle = open(file=json_file_path, mode="r")
        import json
        company_data = json.load(my_json_file_handle) # load() is read method
        my_json_file_handle.close()
        return company_data


print("#"*40, end="\n\n")
################################

print("Store company details and get company details")
print("-"*20)
# ----------------

EmployeeClassVersion3.store_company_details("XYZ Company", "XYZ Location")
# Automatically, Internally, class object that is, EmployeeClassVersion1 is passed to 1st argument in
# method definition that is 'cls'

company_details = EmployeeClassVersion3.get_company_details()
print(company_details)

print("#"*40, end="\n\n")
################################

print("Create 2 objects to store 2 employee details")
print("-"*20)
# ----------------

e1 = EmployeeClassVersion3()
e2 = EmployeeClassVersion3()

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

print("Write company details to json file")
print("-"*20)
# ----------------

EmployeeClassVersion3.write_company_details_to_json("company-details.json")
print("Created company-details.json, please check")

print("#"*40, end="\n\n")
################################

print("Get company details from json file")
print("-"*20)
# ----------------

company_details = EmployeeClassVersion3.get_company_details_from_json_file("company-details.json")
print(company_details)

print("#"*40, end="\n\n")
################################
