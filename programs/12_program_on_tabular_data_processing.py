"""
Program on tabular data processing using pandas library
"""

"""
Problem Statement:

Get data from

log_report_1.txt
log_report_2.json
mydb.db
web_scraping_data.json

then

consolidate all data

then 

Write to 

final_report.csv
final_report.xlsx
final_report.json
send it to database
"""

print("Get data from log_report_1.txt")
print("-"*20)
# ----------------

import pandas as pd
log_report_1_df = pd.read_csv("log_report_1.txt", sep="\t")
# default sep=","
print(log_report_1_df)

print("#"*40, end="\n\n")
################################

print("Get data from log_report_2.json")
print("-"*20)
# ----------------

import pandas as pd
log_report_2_df = pd.read_json("log_report_2.json")
print(log_report_2_df)

print("#"*40, end="\n\n")
################################

print("Rotate Dataframe")
print("-"*20)
# ----------------

log_report_2_df = log_report_2_df.transpose() # rotate
print(log_report_2_df)

print("#"*40, end="\n\n")
################################

print("List of columns")
print("-"*20)
# ----------------

print(log_report_2_df.columns)

print("#"*40, end="\n\n")
################################

print("List of columns after rename")
print("-"*20)
# ----------------

log_report_2_df.columns = ["IP", "DATE", "URL"]
print(log_report_2_df.columns)

print("#"*40, end="\n\n")
################################

print("Get data from mydb.db")
print("-"*20)
# ----------------

import sqlite3
mydb_connection = sqlite3.connect("mydb.db")

my_db_df = pd.read_sql("SELECT * FROM mylogtable", mydb_connection)
print(my_db_df)

print("#"*40, end="\n\n")
################################

# BELOW CODE WILL GIVE ERROR, BECAUSE web_scraping_data.json
# data is not compatible to make tabular data
# print("Get data from web_scraping_data.json")
# print("-"*20)
# # ----------------
#
# import pandas as pd
# web_scraping_data_df = pd.read_json("web_scraping_data.json")
# print(web_scraping_data_df)
#
# print("#"*40, end="\n\n")
# ################################

print("Get data from web_scraping_data.json")
print("-"*20)
# ----------------

my_json_file_handle = open(file="web_scraping_data.json", mode="r")

import json
web_scraping_json_file_content = json.load(my_json_file_handle)

my_json_file_handle.close()

print(web_scraping_json_file_content)

print("#"*40, end="\n\n")
################################

# Keeping all values in list, so that we can pass all values
# to DataFrame class to create object

print("put title tag text in list")
print("-"*20)
# ----------------

web_scraping_json_file_content["title_tag_text"] = [  web_scraping_json_file_content["title_tag_text"]  ]
print(web_scraping_json_file_content)

print("#"*40, end="\n\n")
################################


print("put script_tag_attributes and its values also in list ")
print("-"*20)
# ----------------

# Add new key, "Attribute Names" and keep attribute names in list
web_scraping_json_file_content["Attribute Names"] = list(web_scraping_json_file_content["script_tag_attributes"].keys())
web_scraping_json_file_content["Attribute Values"] = list(web_scraping_json_file_content["script_tag_attributes"].values())

# Remove old Key
# 'script_tag_attributes'
web_scraping_json_file_content.pop("script_tag_attributes")

print(web_scraping_json_file_content)

# Example
#
# 'script_tag_attributes': {'defer': '', 'data-domain': 'python.org', 'src': 'https://analytics.python.org/js/script.outbound-links.js'},

# web_scraping_json_file_content["script_tag_attributes"] = {'defer': '', 'data-domain': 'python.org', 'src': 'https://analytics.python.org/js/script.outbound-links.js'},

# New Key = "Attribute Names"
# web_scraping_json_file_content["script_tag_attributes"].keys() = [defer', 'data-domain', 'src']

# New Key = "Attribute Values"
# web_scraping_json_file_content["script_tag_attributes"].values() = ['', 'python.org', 'https://analytics.python.org/js/script.outbound-links.js']

print("#"*40, end="\n\n")
################################

print("Create DataFrame class object using web_scraping_json_file_content")
print("-"*20)
# ----------------

web_scrapping_data_df = pd.DataFrame(web_scraping_json_file_content.values())
print(web_scrapping_data_df)

print("#"*40, end="\n\n")
################################


print("Rotate Dataframe")
print("-"*20)
# ----------------

web_scrapping_data_df = web_scrapping_data_df.transpose()
print(web_scrapping_data_df)

print("#"*40, end="\n\n")
################################

print("After rename, list of columns names")
print("-"*20)
# ----------------

web_scrapping_data_df.columns =web_scraping_json_file_content.keys()
print(web_scrapping_data_df)

print("#"*40, end="\n\n")
################################

print("""
log_report_1_df
log_report_2_df
my_db_df

Merge, all 3, one below the other
""")
print("-"*20)
# ----------------

all_in_one_df = pd.concat([log_report_1_df, log_report_2_df, my_db_df], ignore_index=True, axis=0)
# axis=1 : Horizontal merging
# axis=0 : Vertical merging
print(all_in_one_df)

print("#"*40, end="\n\n")
################################

print("""
all_in_one_df
web_scrapping_data_df
merge these 2
""")
print("-"*20)
# ----------------

all_in_one_df = pd.concat([all_in_one_df, web_scrapping_data_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
################################

print("Empty Cells")
print("-"*20)
# ----------------

print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
################################

print("Fill Empty Cells with 'python training'")
print("-"*20)
# ----------------

all_in_one_df = all_in_one_df.fillna('python training')
print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
################################

print("Write to files and database")
print("-"*20)
# ----------------

# rename columns to compatible with xml, so replaced space with _
all_in_one_df["attribute_names"] = all_in_one_df["Attribute Names"]
all_in_one_df.pop("Attribute Names")

all_in_one_df["attribute_values"] = all_in_one_df["Attribute Values"]
all_in_one_df.pop("Attribute Values")

all_in_one_df.to_csv("final_report.csv", index=False)
all_in_one_df.to_excel("final_report.xlsx", index=False)

all_in_one_df.to_json("final_report_1.json")
temp_df = all_in_one_df.transpose() # Rotate
temp_df.to_json("final_report_2.json")

all_in_one_df.to_xml("final_report.xml")

import sqlite3
mydb_connection = sqlite3.connect("mydb.db")
all_in_one_df.to_sql("web_scraping_data_table", con=mydb_connection, if_exists="replace")

print("""
Created below files and tables,
please check files and database
final_report.csv
final_report.xlsx
final_report_1.json
final_report_2.json
final_report.xml
also
one new table in database i.e web_scraping_data_table
""")

print("#"*40, end="\n\n")
################################

