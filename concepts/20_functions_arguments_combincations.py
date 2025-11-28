"""
We can combine all-types/few-combinations of arguments in function, that is,
1. positional arguments
2. keyword arguments
3. variable positional arguments
4. variable keyword arguments
"""

"""
To combine above arguments in one function then we need to follow order

1st put all positional arguments IF ANY
then
Variable positional arguments IF ANY
then
put all keyword arguments IF ANY
then
put variable keyword arguments IF ANY

"""

"""
How to know whether it is positional or keyword arguments.
Before * or Before *var_args, all arguments are treated as positional arguments
After * or After *var_args, all arguments are treated as keyword arguments
"""