"""
Reading and writing to text file
"""

"""
To read or write to text file, we need to follow 3 steps
Step-1: Connect to file
Step-2: Read and write to file
Step-3: Disconnect from file
"""

"""
We have functions/methods for all 3 steps
Step-1: Connect to file
    - open() function
Step-2: Read and write to file
    - FOR WRITING: 1) write() method 2) writelines() method 3) print-function
    - FOR READING: 1) read() method 2) readlines() method 3) readline() method
Step-3: Disconnect from file
    - close() method
"""


# ----------------
# Different Modes
##############
# mode "w":
#       -- Write only mode
#       -- It will create new file
#       -- IMPORTANT: It will erase existing file content and make it empty file
# mode "r":
#       -- Read only mode
#       -- It will NOT create new file
# mode "a":
#       -- Write/Append only mode
#       -- It will create new file only if file not present
#       -- It will append to existing content
################################

# ----------------
# Add + to enable read / write mode
##############
# w+, a+, r+
################################

print("All write operations:")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="w")
# OR
my_out_file_handle = open(r"my_out_file.txt", "w")
# r -> raw string

# Step-2: write to file
# ----------------

# Our Data
x = 10
y = "Python"

# 1) write() method: will take single value in string
my_out_file_handle.write(str(x)+"\n")
my_out_file_handle.write(y+"\n")

# 2) writelines() method: will take multiple values in list/tuple/any-other-collections
my_list = [str(x)+"\n", y+"\n"]
my_out_file_handle.writelines(my_list)

# 3) print-function: We can pass individual values
print(x, y, 20, "Java", sep="\n", file=my_out_file_handle)
# This print will write to file
# No need to convert 20 to string, print-function will take care of that

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("Created my_out_file.txt, Please check")

print("#"*40, end="\n\n")
################################

print("Reading from my_out_file.txt using 1) read() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read text file using 1) read() method
# ----------------
# read() method : will return entire file content in ONE-STRING
file_content = my_out_file_handle.read()
print("file_content:", file_content, sep="\n", end="\n\n")

print("file_content in raw format:", repr(file_content), sep="\n", end="\n\n")

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Reading from my_out_file.txt using 2) readlines() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read text file using 2) readlines() method
# ----------------
# readlines() method : will return entire file content in ONE-LIST
file_content = my_out_file_handle.readlines()
print("file_content:", file_content, sep="\n", end="\n\n")

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Reading from my_out_file.txt using 3) readline() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read text file using 2) readline() method
# ----------------
# readline() method : will return ONE-LINE
file_content = my_out_file_handle.readline()
print("1st line:", file_content, sep="\n", end="\n\n")

file_content = my_out_file_handle.readline()
print("2nd line:", file_content, sep="\n", end="\n\n")

file_content = my_out_file_handle.readline()
print("3rd line:", file_content, sep="\n", end="\n\n")

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Reading from my_out_file.txt using 4) Using for-loop to read line by line")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read text file using for-loop
# ----------------
for each_line in my_out_file_handle:
    print("Each Line:", each_line)

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Reading from my_out_file.txt using 5) Using while-loop to read line by line")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_out_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read text file using while-loop
# ----------------

# line  ="" # Empty string represent End Of File

while True:
    each_line = my_out_file_handle.readline()
    if each_line == "": # EOF
        break
    else:
        print("Each Line:", each_line)

# Step-3: Disconnect from file
# ----------------
my_out_file_handle.close()

print("#"*40, end="\n\n")
################################
