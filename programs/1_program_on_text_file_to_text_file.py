"""
Problem Statement:

Get data from sample_data.txt file

then
extract
IP
DATE
URL
from the lines starting with IP address

then
write extracted data to log_report_1.txt

Expected file content in log_report_1.txt
----------------
        IP                          DATE                        URL
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
----------------
"""

"""
Directory operations: use 'os' library
https://docs.python.org/3/library/os.html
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

print("Access and print each line")
print("-"*20)
# ----------------

for each_line in log_file_content:
    print("Each Line:", each_line)
    print("type of Each Line:", type(each_line))

print("#"*40, end="\n\n")
################################

print("print only IP Address lines")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        print("Each Line:", each_line)

print("#"*40, end="\n\n")
################################

print("Extract IP: PARTIAL OUTPUT")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        ip = each_line[0:15]
        print(ip)

print("#"*40, end="\n\n")
################################

print("Extract IP: 1-way")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        start_index = 0
        end_index = each_line.find(" ")
        ip = each_line[start_index : end_index]
        print(ip)

print("#"*40, end="\n\n")
################################

# ----------------
# Example:
# ----------------
# >>> # Learning find() method
# >>> # Feature-1
# >>> my_string = "WEL COME"
# >>> my_string.find("E") # Returns index of 1st occurance of 'E'
# 1
# >>> # Feature-2
# >>> my_string = "WEL COME"
# >>> my_string.find("E", 3) # Find index of 'E' and start from index-3 instead of from beginning
# 7
# >>> # Feature-3
# >>> my_string = "WEL COME"
# >>> my_string.find("COME") # Returns index of 'C'
# 4
# >>> # Feature-4
# >>> my_string = "WEL COME"
# >>> my_string.find("XYZ") # Returns -1 if not found
# -1
################################

print("Extract IP: 2-way")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        print("splitted data:", sp, end="\n\n")
        ip = sp[0]
        print(ip)

print("#"*40, end="\n\n")
################################

# ----------------
# Example:
# ----------------
# >>> # Exploaring split() method
# >>> # Feature-1
# >>> my_string = "WEL COME"
# >>> my_string.split() # Default split by SPACE
# ['WEL', 'COME']
# >>> # Feature-2
# >>> my_string = "WEL COME"
# >>> my_string.split("CO")
# ['WEL ', 'ME']
# >>>
################################

print("Extract Date")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted data:", sp, end="\n\n")
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:50'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]
        print(ip, dt)

print("#"*40, end="\n\n")
################################

print("Extract IP, Date, URL")
print("-"*20)
# ----------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted data:", sp, end="\n\n")
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:50'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        start_index = 1
        end_index = -1
        url = raw_url[start_index : end_index]
        print(ip, dt, url, sep="\t")

print("#"*40, end="\n\n")
################################

print("Extract IP, Date, URL and write to log_report_1.txt file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_1.txt", mode="w")

print("IP", "DATE", "URL", sep="\t", file=my_file_handle)

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted data:", sp, end="\n\n")
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:50'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        start_index = 1
        end_index = -1
        url = raw_url[start_index : end_index]
        print(ip, dt, url, sep="\t", file=my_file_handle)

my_file_handle.close()

print("Created log_report_1.txt file, Please check")

print("#"*40, end="\n\n")
################################
