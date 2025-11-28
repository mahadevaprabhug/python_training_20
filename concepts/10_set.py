"""
set:
        -- We have option to store multiple values like list of employee names
        -- We can KEEP UNIQUE values
        -- We don't have index number for each value
        -- It is unordered
"""

print("set PART-1:")
print("Store Values")
print("-"*20)
# ----------------

my_set = {"emp-1", "emp-2", "emp-3", "emp-1", "emp-2", "emp-3"}
print(my_set)
# OR
my_set = set(["emp-1", "emp-2", "emp-3", "emp-1", "emp-2", "emp-3"])
print(my_set)

print("#"*40, end="\n\n")
################################

# ----------------
# Indexes:
##############
# Since we dont have indexes in set,
#   -- if we need index numbers then we can convert to either list/tuple
#       Example: L = list(my_set)
#   -- OR we can directly iterate using loops like for-loop
################################

print("set PART-2:")
print("METHODS present in set class:")
print("-"*20)
# ----------------

print(dir(my_set))
# OR
print(dir(set))

print("#"*40, end="\n\n")
################################

print("set PART-3:")
print("union, intersection, difference methods:")
print("-"*20)
# ----------------

python_course_candidates = {"emp-1", "emp-2", "emp-3", "emp-4"}
java_course_candidates = {"emp-3", "emp-4", "emp-5", "emp-6"}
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


print("set PART-3:")
print("union, intersection, difference methods:")
print("-"*20)
# ----------------

python_course_candidates = {"emp-1", "emp-2", "emp-3", "emp-4"}
print("python_course_candidates:", python_course_candidates)

# Add "emp-5" to set
python_course_candidates.add("emp-5")
print("python_course_candidates after adding 'emp-5':", python_course_candidates, end="\n\n")

# Remove "emp-2"
python_course_candidates.discard("emp-2")
print("python_course_candidates after removing 'emp-2':", python_course_candidates, end="\n\n")

# update() method
java_course_candidates = {"emp-3", "emp-4", "emp-5", "emp-6"}
print("java_course_candidates:", java_course_candidates, end="\n\n")
python_course_candidates.update(java_course_candidates)
print("python_course_candidates after updating java_course_candidates:", python_course_candidates, end="\n\n")

print("#"*40, end="\n\n")
################################
