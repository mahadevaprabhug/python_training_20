"""
2 Things here
1. list of directories where import will search for files/package to import
2. how to add new directory/location to import search list
"""

print("1. list of directories where import will search for files/package to import")
print("-"*20)
# ----------------

import sys
print(sys.path)

print("#"*40, end="\n\n")
################################

print("2. how to add new directory/location to import search list")
print("-"*20)
# ----------------

import sys
sys.path.append(r"D:\mylib1")
sys.path.append(r"D:\mylib2")
sys.path.append(r"D:\mylib3")
print(sys.path)

print("#"*40, end="\n\n")
################################
