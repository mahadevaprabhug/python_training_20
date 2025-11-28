"""
list:
        -- We have option to store multiple values like list of employee names
        -- We can KEEP DUPLICATE values
        -- Automatically index number will be assigned to every value
"""

print("list PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ----------------

my_list = [10, 12.5, "Java", "Python", (100, 200), [100, 200, 300]]
print("my_list", my_list)

print("#"*40, end="\n\n")
################################

print("list PART-2")
print("Indexing is similar to strings, so all 4things will work here as well")
print("In this example, we are accessing single values only")
print("-"*20)
# ----------------

my_list = [10, 12.5, "Java", "Python", (100, 200), [100, 200, 300]]
print("my_list", my_list, end="\n\n")

print("0th Value:", my_list[0])
print("1st Value:", my_list[1])
print("2nd Value:", my_list[2])
print("3rd Value:", my_list[3])
print("4th Value:", my_list[4])
print("4th Value:", my_list[5])

print("#"*40, end="\n\n")
################################

print("list PART-3")
print("METHODs present inside list object")
print("-"*20)
# ----------------

print(dir(my_list))
# OR
print(dir(list))

print("#"*40, end="\n\n")
################################

print("list PART-4")
print("trying  count() and index() methods")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-1", "emp-4", "emp-5"]
print("my_list", my_list, end="\n\n")

count_of_emp1 = my_list.count("emp-1")
print("count_of_emp1", count_of_emp1) # 2

index_of_emp4 = my_list.index("emp-4") # 3
print("index_of_emp4", index_of_emp4)

print("#"*40, end="\n\n")
################################

print("list PART-5")
print("ADD/Update/REMOVE")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list", my_list, end="\n\n")

# Add
my_list.append("emp-6")
print("my_list after appending 'emp-6':", my_list, end="\n\n")

# Update
my_list[1] = "emp-20"
print("my_list after updating 'emp-2' with 'emp-20':", my_list, end="\n\n")

# Remove
my_list.pop(2)
print("my_list after removing emp-3:", my_list, end="\n\n")

print("#"*40, end="\n\n")
################################
