"""
Problem Statement:

Get data from log_report_1.txt file

then
extract
IP
DATE
URL
from the lines starting with IP address

then

create dictionary with extracted data

then

write to log_report_5.json file

Expected dictionary:
----------------
my_dictionary = {
    0 : {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://www.jafsoft.com/asctortf/' },
    1: {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF' },
    2 : {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://www.jafsoft.com/asctortf/' },
    3 : {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://www.jafsoft.com/asctortf/' },
    4 : {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://www.jafsoft.com/asctortf/' },
    5 : {"IP": '123.123.123.123', "DATE": '26/Apr/2000', "URL": 'http://www.jafsoft.com/asctortf/' },
}
----------------
"""

print("Get Data From log_report_1.txt file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_1.txt", mode="r")
log_file_content = my_file_handle.readlines()
my_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
################################

print("Remove 1st value from log_file_content which is heading")
print("-"*20)
# ----------------

# log_file_content = log_file_content[1:]
# OR
log_file_content.pop(0)
print(log_file_content)

print("#"*40, end="\n\n")
################################

# ----------------
# Example
# ----------------
# >>> D = {}
# >>> each_line_dictionary = {"IP":'123', "DATE":"20/apr", "URL":'www'}
# >>> D[0]=each_line_dictionary
# >>> D
# {0: {'IP': '123', 'DATE': '20/apr', 'URL': 'www'}}
# >>> each_line_dictionary = {"IP":'123', "DATE":"20/apr", "URL":'www'}
# >>> D[1]=each_line_dictionary
# >>> D
# {0: {'IP': '123', 'DATE': '20/apr', 'URL': 'www'}, 1: {'IP': '123', 'DATE': '20/apr', 'URL': 'www'}}
# >>>
################################

print("Extract IP, Date, URL and create dictionary")
print("-"*20)
# ----------------

my_dictionary = {}
key = 0
for each_line in log_file_content:
    # Example: each_line = '123.123.123.123\t26/Apr/2000\thttp://www.jafsoft.com/asctortf/\n',
    if each_line.startswith("123"):
        sp = each_line.split("\t")
        # print("splitted data:", sp, end="\n\n")
        ip = sp[0]
        dt = sp[1]

        url = sp[2]
        # remove \n at the end
        url = url.strip("\n") #strip to remove something from ends only

        each_line_dictionary = {"IP": ip, "DATE": dt, "URL": url}
        my_dictionary[key] = each_line_dictionary
        key += 1

print(my_dictionary)
print("#"*40, end="\n\n")
################################

print("Writing to log_report_5.json file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_5.json", mode="w")

import json
json.dump(my_dictionary, my_file_handle)

my_file_handle.close()

print("Created log_report_5.json file")

print("#"*40, end="\n\n")
################################

print("Reading from log_report_5.json file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_5.json", mode="r")

import json
json_file_content = json.load(my_file_handle)

my_file_handle.close()

print("json_file_content:", json_file_content, sep="\n", end="\n\n")

print("type of json_file_content:", type(json_file_content), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
################################
