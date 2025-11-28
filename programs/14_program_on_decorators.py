"""
Write 6th program, using decorators
"""

"""
List of software design pattern:
https://en.wikipedia.org/wiki/Software_design_pattern
"""

"""
Decorator: Design Pattern, 
If we are writing more than one function and in all the functions
few logic is common then we can write function as per the instruction
given in decorator design pattern so that we can reuse the code which
is getting repeated in all other functions.
"""

print("WITHOUT Using Decorator")
print("-"*20)
# ----------------

def log_process_function(a,b):
    print("opening file")
    print(a+b)
    print("closing file")

def write_to_text_file_function(a,b):
    print("opening file")
    print(a+b)
    print("closing file")

def write_to_json_file_function(a,b):
    print("opening file")
    print(a+b)
    print("closing file")

log_process_function(10, 20)
write_to_text_file_function(10, 20)
write_to_json_file_function(10, 20)

print("#"*40, end="\n\n")
################################

# ----------------
# Requirement:
# ----------------
# In all the functions

# print("opening file")
# print("closing file")
#
# getting repeated in between, so we need to reuse using decorator functions
################################

print("Writing decorator function")
print("-"*20)
# ----------------

def my_log_process_decorator(my_function):
    def decorated_function(a, b):
        print("opening file")
        my_function(a, b)
        print("closing file", end="\n\n")
    return decorated_function

print("#"*40, end="\n\n")
################################

print("using Decorator Function: PARTIAL IMPLEMENTATION")
print("-" * 20)
# ----------------

def log_process_function(a,b):
    print(a+b)

nested_function = my_log_process_decorator(log_process_function)
nested_function(10,20)

def write_to_text_file_function(a,b):
    print(a+b)

nested_function = my_log_process_decorator(write_to_text_file_function)
nested_function(10,20)

def write_to_json_file_function(a,b):
    print(a+b)

nested_function = my_log_process_decorator(write_to_json_file_function)
nested_function(10,20)

print("#" * 40, end="\n\n")
################################

print("using Decorator Function: FINAL IMPLEMENTATION")
print("-" * 20)
# ----------------

@my_log_process_decorator
def log_process_function(a,b):
    print(a+b)

log_process_function(10, 20)

# @my_log_process_decorator will take care of executing below 2 steps
# nested_function = my_log_process_decorator(log_process_function)
# nested_function(10,20)

@my_log_process_decorator
def write_to_text_file_function(a,b):
    print(a+b)

write_to_text_file_function(10, 20)

# @my_log_process_decorator will take care of executing below 2 steps
# nested_function = my_log_process_decorator(write_to_text_file_function)
# nested_function(10,20)

@my_log_process_decorator
def write_to_json_file_function(a,b):
    print(a+b)

# @my_log_process_decorator will take care of executing below 2 steps
# nested_function = my_log_process_decorator(write_to_json_file_function)
# nested_function(10,20)

print("#" * 40, end="\n\n")
################################
