"""
Exceptions Handling:
"""

# print("WITHOUT handling exceptions")
# print("-"*20)
# # ----------------
#
# a = 10
# b = 0
# result = a/b
# print(result)
#
# print("#"*40, end="\n\n")
# ################################

print("Handling exceptions")
print("We got 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block ")
print("In this example, we will use 1) try-block 2) except-block")
print("-"*20)
# ----------------

try:
    pass
    # Keep all the code which we want to monitor for error
    # If any error comes in this code then
    # PROGRAM WILL NOT TERMINATE ABRUPTLY,
    # instead it will send to 'except'-block
except:
    pass
    # In except-block, we will write code to solve problem happened
    # in try-block

print("#"*40, end="\n\n")
################################

print("Handling exceptions with example")
print("We got 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block ")
print("In this example, we will use 1) try-block 2) except-block")
print("-"*20)
# ----------------

try:
    a = 10
    b = 0
    result = a/b
    print("Result = ", result)
except:
    print("Reached except-block")

print("#"*40, end="\n\n")
################################

# ----------------
# How exceptions handling works?
# ----------------
# - If we want to handle exceptions using try-except block
#   then we need to have exception-classes for those errors
#   then only we can handle errors using try-except block
#
# - if we DON'T have exception class for any error
#   then that error we CAN'T handle using try-except block.
#   Even though code is present inside try-block,
#   program will terminate abruptly
#
# - Few exception classes are present in builtins
#
# - default 'except-block' which we wrote above
#   will be able to understand/handle all builtin exceptions
#
# - If we are using libraries, all most all libraries will
#   provide exception classes for the error occurrs
#   during using that library
#
# - for any other type of error, we need to write exception-class
#   so that we can handle using try-except block
#
# - 'Exception' builtin class is super class for all exception classes
#
# - We can specify class name in except-block
################################

print("Writing class names in 'except-block'")
print("-"*20)
# ----------------

try:
    L = ["Python", "Java"]
    print("100th course is:", L[100]) # Index Error

except ZeroDivisionError: # 1-way to specify class name
    print("Reached except-block")
    print("This is ZDE")
except NameError as ne: # 2-way to specify where we can store error message
    print("Reached except-block")
    print("This is NE and error message is:", ne)
except Exception as e:
    print("Reached default except-block")
    print("Error message is:", e)

print("#"*40, end="\n\n")
################################

print("Using all 4 blocks")
print("1) try-block 2) except-block 3) else-block 4) finally-block ")
print("-"*20)
# ----------------

try:
    print("Reached try-block")
    print("opening file for writing")
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="w")
    print("file open success")
except Exception as e:
    print("Reached except-block")
    print("In this block, we are handling only open() function error like file-not-found, permission error and so on")
else:
    print("Reached else-block")
    print("Writing to file")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    print("All write completed")
finally:
    print("Reached finally-block")
    try:
        print("Closing file handle")
        my_file_handle.close()
        print("File handle closed")
    except Exception as e:
        print("Reached except-block")
        print("Not able to close file handle")
        print("Error message is:", e)

print("#"*40, end="\n\n")
################################


# ----------------
# about 'else-block'
# ----------------
# - 'else-block' will execute only if 'try-block' is successful
################################

# ----------------
# about 'finally-block'
# ----------------
# - if 'try-block' success/failed, BUT finally block will execute
# - if 'except-block' success/failed, BUT finally block will execute
# - if 'else-block' success/failed, BUT finally block will execute
#
# So, any block success/failed, finally-block will always execute
#   tasks which we are doing irrespective of success/failure then
#   that tasks we can keep it in finally-block. like closing DB connection, file,
#   release resources etc. which we do in both failure and success case.
################################

print("User defined exception class example-1")
print("-"*20)
# ----------------

# Minimal and mandatory step is: our new exception class
# should be sub-class of 'Exception' class
# OR
# if some classes are already subclass of 'Exception' class
# (like all builtin exception classes) then we can extend that
# class to create our class

class MyError(Exception):
    pass

# - MyError class is empty class but valid exception class
# - valid exception class means, we can use this class in try-except block
#   and except block will understand this class

try:
    x = 10

    if x == 10:
        raise MyError("Here Value of x is 10")
    if x > 10:
        raise MyError("Here Value of x is greater than 10")
    if x < 10:
        raise MyError("Here Value of x is less than 10")
except MyError as e:
    print("Reached MyError except-block")
    print("Error message is:", e)

print("#"*40, end="\n\n")
################################

print("User defined exception class example-2")
print("-"*20)
# ----------------

class MyError(Exception):
    def __init__(self, message, some_code):
        self.message = message
        self.some_code = some_code
    def debug(self):
        return "This is debug message"
    def help(self):
        return "This is help message"

# - MyError class is empty class but valid exception class
# - valid exception class means, we can use this class in try-except block
#   and except block will understand this class

try:
    x = 10

    if x == 10:
        raise MyError("Here Value of x is 10")
    if x > 10:
        raise MyError("Here Value of x is greater than 10")
    if x < 10:
        raise MyError("Here Value of x is less than 10")
except MyError as e:
    print("Reached MyError except-block")
    print("Error message is:", e.message)
    print("Error Code:", e.some_code)
    print("How to debug:", e.debug())
    print("How to help:", e.help())

print("#"*40, end="\n\n")
################################
