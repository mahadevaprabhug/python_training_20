"""
for-loop: Use it for iterating any collection like string, list, tuple and any other collection.
"""
print("for-loop with strings:")
print("-"*20)
# ----------------

my_string = "Python"
print("my_string = ", my_string, end="\n\n")

for i in my_string:
    print("Value of i is:", i)

print("#"*40, end="\n\n")
################################

print("for-loop with list/tuple/any other collection:")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3"]
print("my_list = ", my_list, end="\n\n")

for j in my_list:
    print("Value of j is:", j)

print("#"*40, end="\n\n")
################################

print("for-loop with Dictionary:")
print("-"*20)
# ----------------

my_dictionary = {"course": "python", "mode": "online", "trainer": "XYZ Trainer"}
print("my_dictionary = ", my_dictionary, end="\n\n")

for k in my_dictionary: # It will iterate key
    print("Key is:", k)
    print("Value of k is:", my_dictionary[k], end="\n\n")

print("#"*40, end="\n\n")
################################

print("'break-statement': we can manually end the for-loop ")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5", "emp-6"]
print("my_list = ", my_list, end="\n\n")

for j in my_list:
    print("Value of j is:", j)
    if j == "emp-4":
        print("\nGot Value:", j)
        print("So, Manually we are ending for-loop using 'break-statement'.")
        break

print("#"*40, end="\n\n")
################################

print("'continue-statement': we can manually skip current iteration and send it for next iteration. ")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4", "emp-3", "emp-5", "emp-6"]
print("my_list = ", my_list, end="\n\n")

# If value is 'emp-3', we want to skip current iteration and send it for next iteration.
# Because that value is not required to process
for j in my_list:
    if j == "emp-3":
        print("\nGot Value:", j)
        print("Skipping current iteration and send it for next iteration using continue-statement.")
        continue
    print("Value of j is:", j)

print("#"*40, end="\n\n")
################################
