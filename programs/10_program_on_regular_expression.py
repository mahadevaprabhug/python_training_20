"""
Program on regular expression

Library: re
Documentation: https://docs.python.org/3/library/re.html
"""

"""
Problem Statement:

Get data sample_data.txt
then
extract
IP
DATE
URL
using regular expression
"""

print("Get data from sample_data.txt file")
print("-"*20)
# ----------------

my_file_handle = open(file="sample_data.txt", mode="r")
log_file_content = my_file_handle.readlines()
my_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
################################


print("Check whether line is starting with IP Address: Providing actual IP")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    match_result = re.match('123.123.123.123', each_line)
    print("Each line:", each_line)
    print("Match result:", match_result)
    print("-"*20, end="\n\n")

print("#"*40, end="\n\n")
################################

print("Check whether line is starting with IP Address: Providing pattern for IP")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    # match_result = re.match('123.123.123.123', each_line)
    # OR
    # match_result = re.match('\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d', each_line)
    # OR
    match_result = re.match(r'\d{1,3}.\d{1,3}\.\d{1,3}\.\d{1,3}', each_line)
    print("Each line:", each_line)
    print("Match result:", match_result)
    print("-"*20, end="\n\n")

# COMMENT-1
r"""
Regular Expression:

Identifiers:
---------------------
\d -> use \d to tell any ONE digit between 0 to 9
\D -> use \D to tell any ONE non-digit. Means, any character except digit
. -> use . to tell any ONE some character
\. -> to tell DOT only
\s -> to tell one space
\S -> to tell any ONE character except space
\w -> to tell any one character in this group of character [a-zA-Z0-9_]
\W -> to tell any one character, except character [^a-zA-Z0-9_]

# We can create custom Identifier using []
[a9mx] -> Any one character in this group. i.e,
    it can be 'a' or it can be '9' or it can be 'm' or it can be 'x'
---------------------

We can provide Quantity
---------------------
\d{3} -> represents \d 3 times
\d{1, 3} -> represents \d 1 time or 2 times or 3 times
---------------------

"""

print("#"*40, end="\n\n")
################################

print("Extract IP")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    match_result = re.match(r'((\d{1,3}).(\d{1,3})\.(\d{1,3})\.(\d{1,3}))', each_line)
    if match_result is not None:
        entire_ip = match_result.group(1)
        first_ip = match_result.group(2)
        second_ip = match_result.group(3)
        third_ip = match_result.group(4)
        fourth_ip = match_result.group(5)

        print("Entire IP:", entire_ip)
        print("First IP:", first_ip)
        print("Second IP:", second_ip)
        print("Third IP:", third_ip)
        print("Fourth IP:", fourth_ip)
        print("-"*20, end="\n\n")


# COMMENT-1
r"""
put () to IP address to capture
- this is called grouping
- each group will be having index number starting from 1
"""

print("#"*40, end="\n\n")
################################

print("Extract IP, DATE")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt)

# COMMENT-1
r"""

Modifiers
-----------
* -> to tell 0 or more times
+ -> to tell 1 or more times
? -> to tell 0 or 1 time
-----------

Examples
-----------
a* -> 0 or more times character 'a' will come
\d+ -> 1 or more times any digit will come
-----------

"""

# COMMENT-2
r"""
26/Apr/2000

26
---
\d\d # Exactly 2 numbers
\d{2} # Exactly 2 numbers
[0-9][0-9] # Exactly 2 numbers
[0-9]{2} # Exactly 2 numbers
\d[0-9] # Exactly 2 numbers
[0-9]\d # Exactly 2 numbers

\d{1,2} # minimum 1 digit, maximum 2 digits
[0-9]{1,2} # minimum 1 digit, maximum 2 digits
\d?\d # minimum 1 digit, maximum 2 digits
[0-9]?[0-9] # minimum 1 digit, maximum 2 digits
\d?[0-9] # minimum 1 digit, maximum 2 digits
[0-9]?\d # minimum 1 digit, maximum 2 digits
---

Apr
---
# NOTE: We are creating custom identifier for month

# 1-way
[A-Z][a-z][a-z]

# OR

# 2-way
[A-Z][a-z]{2}

# OR

# 3-way
[A-Za-z]{3}

# OR

# 4-way
(Jan|Feb|Mar)

---

"""

print("#"*40, end="\n\n")
################################

print("Extract IP, DATE, URL")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9?]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url)



# COMMENT
r"""

http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF

We will create custom identifier for matching URL
http[s]?://[a-zA-Z./_0-9?]+
"""

print("#"*40, end="\n\n")
################################
