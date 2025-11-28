"""
Tuple:
        -- We have option to store multiple values like list of employee names
        -- We can KEEP DUPLICATE values
        -- Automatically index number will be assigned to every value
"""

print("Tuple PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "Java", "Python", (100, 200), [100, 200, 300])
print("my_tuple", my_tuple)

print("#"*40, end="\n\n")
################################

print("Tuple PART-2")
print("Indexing is similar to strings, so all 4things will work here as well")
print("In this example, we are accessing single values only")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "Java", "Python", (100, 200), [100, 200, 300])
print("my_tuple", my_tuple, end="\n\n")

print("0th Value:", my_tuple[0])
print("1st Value:", my_tuple[1])
print("2nd Value:", my_tuple[2])
print("3rd Value:", my_tuple[3])
print("4th Value:", my_tuple[4])
print("4th Value:", my_tuple[5])

print("#"*40, end="\n\n")
################################

print("Tuple PART-3")
print("Updating mutable values i.e list present inside tuple object")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "Java", "Python", (100, 200), [100, 200, 300])
print("List present inside tuple object:", my_tuple[5])

print("#"*40, end="\n\n")
################################

print("Tuple PART-4")
print("After adding one more value to list")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "Java", "Python", (100, 200), [100, 200, 300])
my_tuple[5].append(400)
print("List present inside tuple object:", my_tuple)

print("#"*40, end="\n\n")
################################

print("Tuple PART-5")
print("METHODs present inside tuple object")
print("-"*20)
# ----------------

print(dir(my_tuple))
# OR
print(dir(tuple))

print("#"*40, end="\n\n")
################################

print("Tuple PART-6")
print("trying  count() and index() methods")
print("-"*20)
# ----------------

my_tuple = ("emp-1", ("emp-2", "emp-1"), "emp-4", "emp-5")
print("my_tuple", my_tuple, end="\n\n")

count_of_emp1 = my_tuple.count("emp-1")
print("count_of_emp1", count_of_emp1) # 2

index_of_emp4 = my_tuple.index("emp-4") # 3
print("index_of_emp4", index_of_emp4)

print("#"*40, end="\n\n")
################################
