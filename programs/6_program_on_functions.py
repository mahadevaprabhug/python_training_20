"""
Write below functions

Function-1:

Write log_process_function
which takes one argument i.e, log_file_path
then it will read log file, it wil extract, it will create dictionary with extracted data
and return extracted dictionary

Function-2:
write write_to_text_file_function
which takes 2 arguments,
1st argument is extracted data in dictionary,
2nd argument is, out_file_path

Function-3:
write write_to_json_file_function
which takes 2 arguments,
1st argument is extracted data in dictionary,
2nd argument is, out_file_path

"""

print("Writing log_process_function")
print("-"*20)
# ----------------

def log_process_function(log_file_path):
    # Read log file
    my_file_handle = open(file=log_file_path, mode="r")
    log_file_content = my_file_handle.readlines()
    my_file_handle.close()

    # Extract Info
    my_dictionary = {}
    key = 0
    for each_line in log_file_content:
        if each_line.startswith("123"):
            sp = each_line.split(" ")
            # print("splitted data:", sp, end="\n\n")
            ip = sp[0]

            raw_date = sp[3]  # '[26/Apr/2000:00:23:50'
            start_index = 1
            end_index = raw_date.find(":")
            dt = raw_date[start_index: end_index]

            raw_url = sp[10]  # '"http://www.jafsoft.com/asctortf/"'
            start_index = 1
            end_index = -1
            url = raw_url[start_index: end_index]
            each_line_tuple = (ip, dt, url)
            my_dictionary[key] = each_line_tuple
            key += 1

    # Return extracted info
    return my_dictionary

print("#"*40, end="\n\n")
################################

print("Testing log_process_function")
print("-"*20)
# ----------------

received_data = log_process_function(log_file_path=r"sample_data.txt")
print(received_data)

print("#"*40, end="\n\n")
################################

# ----------------
# Example
# ----------------
# >>> data = {0: ('ip', 'dt', 'url'), 1: ('ip', 'dt', 'url')}
# >>> only_values = data.values()
# >>> only_values
# dict_values([('ip', 'dt', 'url'), ('ip', 'dt', 'url')])
# >>>
################################

print("Writing write_to_text_file_function")
print("-"*20)
# ----------------

def write_to_text_file(data_dictionary, out_file_path):
    my_file_handle = open(file=out_file_path, mode="w")

    print("IP", "DATE", "URL", sep="\t", file=my_file_handle)
    for each_line_tuple in data_dictionary.values(): # [('ip', 'dt', 'url'), ('ip', 'dt', 'url')]
        ip = each_line_tuple[0]
        dt = each_line_tuple[1]
        url = each_line_tuple[2]
        print(ip, dt, url, sep="\t", file=my_file_handle)
    my_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Testing write_to_text_file_function")
print("-"*20)
# ----------------

write_to_text_file(received_data,r"log_report_6.txt")
print("Created log_report_6.txt, file")

print("#"*40, end="\n\n")
################################

print("Writing write_to_json_file_function")
print("-"*20)
# ----------------

def write_to_json_file(data_dictionary, out_file_path):
    my_file_handle = open(file=out_file_path, mode="w")
    import json
    json.dump(data_dictionary, my_file_handle)
    my_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Testing write_to_json_file_function")
print("-"*20)
# ----------------

write_to_json_file(received_data,r"log_report_7.json")
print("Created log_report_7.json, file")

print("#"*40, end="\n\n")
################################
