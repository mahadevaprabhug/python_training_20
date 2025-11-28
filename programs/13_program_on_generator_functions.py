"""
write 6th program using generator function
"""

"""
Generator: In some cases, when we want to use multiple values
for one time then instead of keeping multiple values in list/tuple/any-other-collection,
we can generate values(object) on the fly. Using this we can SAVE memory because
we are not storing all values in any collection like list/tuple etc

This is ONE TIME USE only, If we want to use values more than one time
then we need to store in collections like list/tuple etc

"""

print("Writing log_process_function using generator function")
print("-"*20)
# ----------------

def generator_log_process_function(log_file_path):
    # Read log file
    my_file_handle = open(file=log_file_path, mode="r")
    log_file_content = my_file_handle.readlines()
    my_file_handle.close()

    # Extract Info
    # my_dictionary = {}
    # key = 0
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
            yield each_line_tuple
    #         my_dictionary[key] = each_line_tuple
    #         key += 1
    #
    # # Return extracted info
    # return my_dictionary

print("#"*40, end="\n\n")
################################

print("Testing generator_log_process_function")
print("-"*20)
# ----------------

generator_object = generator_log_process_function(log_file_path=r"sample_data.txt")
print(generator_object)
print("\nUsing above generator object, we can generate values whenever we want.\n")

print("#"*40, end="\n\n")
################################

print("Write to log_report_10.txt file")
print("-"*20)
# ----------------

my_file_handle = open(file="log_report_10.txt", mode="w")

print("IP", "DATE", "URL", sep="\t", file=my_file_handle)
for each_line_tuple in generator_object:
    ip = each_line_tuple[0]
    dt = each_line_tuple[1]
    url = each_line_tuple[2]
    print(ip, dt, url, sep="\t", file=my_file_handle)
my_file_handle.close()

print("log_report_10.txt created successfully")

print("#"*40, end="\n\n")
################################
