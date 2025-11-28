"""
Functions: If we want to rewrite/copy-paste same code more than one time in a program
then instead of rewrite/copy-paste same code more than one time in a program, we can
keep that code in a block and REUSE, or we can execute as many times as we want.
"""

print("WITHOUT using functions")
print("-"*20)
# ----------------

a = 10
b = 20
c = a + b
print('Value of c is:', c)

a = 10
b = 20
c = a + b
print('Value of c is:', c)

a = 10
b = 20
c = a + b
print('Value of c is:', c)

a = 10
b = 20
c = a + b
print('Value of c is:', c)

a = 10
b = 20
c = a + b
print('Value of c is:', c)

print("#"*40, end="\n\n")
################################

print("USING functions")
print("-"*20)
# ----------------

# Function Definition
def my_function():
    a = 10
    b = 20
    c = a + b
    print('Value of c is:', c)


# Calling function or function-call
my_function()
my_function()
my_function()
my_function()

print("#"*40, end="\n\n")
################################
