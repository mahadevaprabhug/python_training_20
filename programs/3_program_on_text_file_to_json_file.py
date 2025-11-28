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

create dictionary with extracted data

then

write to log_report_3.json file

Expected dictionary:
----------------
my_list = [
    ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123', '26/Apr/2000', 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF'),
    ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/')
]
----------------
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

# ----------------
# Example:
# ----------------
# >>> L = []
# >>> t = ('ip', 'dt', 'url')
# >>> L.append(t)
# >>> L
# [('ip', 'dt', 'url')]
# >>> t = ('ip', 'dt', 'url')
# >>> L.append(t)
# >>> L
# [('ip', 'dt', 'url'), ('ip', 'dt', 'url')]
# >>>
################################

print("Extract IP, Date, URL")
print("-"*20)
# ----------------
my_list = []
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
        each_line_tuple = (ip, dt, url)
        my_list.append(each_line_tuple)

print(my_list)

print("#"*40, end="\n\n")
################################

print("Writing to log_report_3.json file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_3.json", mode="w")

import json
json.dump(my_list, my_file_handle)

my_file_handle.close()

print("Created log_report_3.json file")

print("#"*40, end="\n\n")
################################

print("Reading from log_report_3.json file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_3.json", mode="r")

import json
json_file_content = json.load(my_file_handle)

my_file_handle.close()

print("json_file_content:", json_file_content, sep="\n", end="\n\n")

print("type of json_file_content:", type(json_file_content), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
################################
