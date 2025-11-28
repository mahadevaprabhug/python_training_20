"""
Frozenset:
        -- We have option to store multiple values like list of employee names
        -- We can KEEP UNIQUE values
        -- We don't have index number for each value
        -- It is unordered
"""

print("Frozenset PART-1:")
print("Store Values")
print("-"*20)
# ----------------

my_fs = frozenset(["emp-1", "emp-2", "emp-3", "emp-1", "emp-2", "emp-3"])
print(my_fs)

print("#"*40, end="\n\n")
################################

# ----------------
# Indexes:
##############
# Since we dont have indexes in frozenset,
#   -- if we need index numbers then we can convert to either list/tuple
#       Example: L = list(my_fs)
#   -- OR we can directly iterate using loops like for-loop
################################

print("Frozenset PART-2:")
print("METHODS present in frozenset class:")
print("-"*20)
# ----------------

print(dir(my_fs))
# OR
print(dir(frozenset))

print("#"*40, end="\n\n")
################################

print("Frozenset PART-3:")
print("union, intersection, difference methods:")
print("-"*20)
# ----------------

python_course_candidates = frozenset({"emp-1", "emp-2", "emp-3", "emp-4"})
java_course_candidates = frozenset({"emp-3", "emp-4", "emp-5", "emp-6"})
print("python_course_candidates:", python_course_candidates)
print("java_course_candidates:", java_course_candidates, end="\n\n")

# union
all_employees = python_course_candidates.union(java_course_candidates)
print("all_employees:", all_employees, end="\n\n")

# Intersection
employees_enrolled_for_both =python_course_candidates.intersection(java_course_candidates)
print("employees_enrolled_for_both:", employees_enrolled_for_both)

# difference
only_enrolled_for_Java = java_course_candidates.difference(python_course_candidates)
print("only_enrolled_for_Java:", only_enrolled_for_Java)

print("#"*40, end="\n\n")
################################
