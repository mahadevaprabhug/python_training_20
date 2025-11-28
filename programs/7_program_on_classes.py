"""
Write class for log process tasks with below methods
1. write method to extract info and return dictionary
2. write method to write to text file
3. write method to write to json file
"""

"""
How we want to use LogProcessClass

l1 = LogProcessClass("sample_data.txt")
l1.extract_info()
l1.write_to_text_file("my_out_file.txt")
l1.write_to_json_file("my_out_file.json")

"""

print("Writing LogProcessClass")
print("-"*20)
# ----------------

class LogProcessClass:
    def __init__(self, log_file_path):
        my_file_handle = open(file=log_file_path, mode="r")
        self.log_file_content = my_file_handle.readlines()
        my_file_handle.close()

    def extract_info(self):
        my_dictionary = {}
        key = 0
        for each_line in self.log_file_content:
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
        return my_dictionary

    def write_to_text_file(self, output_file_name):

        # Get Extracted Data
        data_dictionary = self.extract_info()

        my_file_handle = open(file=output_file_name, mode="w")

        print("IP", "DATE", "URL", sep="\t", file=my_file_handle)
        for each_line_tuple in data_dictionary.values():  # [('ip', 'dt', 'url'), ('ip', 'dt', 'url')]
            ip = each_line_tuple[0]
            dt = each_line_tuple[1]
            url = each_line_tuple[2]
            print(ip, dt, url, sep="\t", file=my_file_handle)
        my_file_handle.close()

    def write_to_json_file(self, output_file_name):
        # Get Extracted Data
        data_dictionary = self.extract_info()

        my_file_handle = open(file=output_file_name, mode="w")
        import json
        json.dump(data_dictionary, my_file_handle)
        my_file_handle.close()

print("#"*40, end="\n\n")
################################

print("Testing LogProcessClass")
print("-"*20)
# ----------------

l1 = LogProcessClass("sample_data.txt")
extracted_data = l1.extract_info()
print("Extracted data", extracted_data)
l1.write_to_text_file("log_report_8.txt")
l1.write_to_json_file("log_report_9.json")

print("""
Created below files, Please check
log_report_8.txt
log_report_9.json
""")

print("#"*40, end="\n\n")
################################
