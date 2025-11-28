"""
while-loop: We can provide the condition and till that condition true, we can execute the loop
"""
print("while-loop example:")
print("-"*20)
# ----------------

x = 0
while x < 5:
    print("Value of x is:", x)
    x = x + 1

print("#"*40, end="\n\n")
################################

print("'break-statement': we can manually end the for-loop ")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5", "emp-6"]
print("my_list = ", my_list, end="\n\n")

index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
    print("Value of j is:", j)
    if j == "emp-4":
        print("\nGot Value:", j)
        print("So, Manually we are ending for-loop using 'break-statement'.")
        break

# Using for-loop

# for j in my_list:
#     print("Value of j is:", j)
#     if j == "emp-4":
#         print("\nGot Value:", j)
#         print("So, Manually we are ending for-loop using 'break-statement'.")
#         break

print("#"*40, end="\n\n")
################################

print("'continue-statement': we can manually skip current iteration and send it for next iteration. ")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4", "emp-3", "emp-5", "emp-6"]
print("my_list = ", my_list, end="\n\n")

# If value is 'emp-3', we want to skip current iteration and send it for next iteration.
# Because that value is not required to process

index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
    if j == "emp-3":
        print("\nGot Value:", j)
        print("Skipping current iteration and send it for next iteration using continue-statement.")
        continue
    print("Value of j is:", j)

# USING for-loop

# for j in my_list:
#     if j == "emp-3":
#         print("\nGot Value:", j)
#         print("Skipping current iteration and send it for next iteration using continue-statement.")
#         continue
#     print("Value of j is:", j)

print("#"*40, end="\n\n")
################################
