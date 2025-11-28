"""
About __ double underscore names

1. __ (double underscore) names are called SYSTEM DEFINED names

2. few names are used by 'object' class
    like __new__, __init__
    when we create object like
    e1 = Employee()
    then internally 2 methods will be called automatically
    1st __new__() method which will construct the object
    then it will call __init__() to initialize the object

3. Few names are used by some builtin functions
    like __len__ for supporting builtin-function len()
    If we call len() function then internally it will call __len__() present in that class

4.For all operators, thery are given __ names
    like for + name is __add__
        for - name is __sub__

    Example: if we use + between 2 int then internally
    + will call __add__ to add 2 numbers

# Documentation: https://docs.python.org/3/reference/datamodel.html#special-method-names

"""