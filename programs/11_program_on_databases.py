"""
Program on databases
"""

"""
Releasing python projects, we need to follow below structure
https://packaging.python.org/en/latest/tutorials/packaging-projects/
"""

"""
Unit testing: 
    - pytest library
Complete testing:
    - Robot Framework 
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

then

Send extracted data to database
"""

"""
How to connect to databases?

python-program  <--Using library--> Any databases

Example:
python-program  <--Using library mysql-connector-python --> MySQL databases
python-program  <--Using library cx-oracle --> Oracle databases
python-program  <--Using library sqlite3 --> SQLITE databases
"""

"""
We need one database.
    - We can use SQLite database
    - SQLite database will not be having any db server
        so, SQLite database is serverless database
    - SQLite database is lightweight database
    - SQLite database is just one file, on the db file, we can execute any SQL queries
"""

"""
How to create and communicate with SQLite database?

2-ways to create and communicate with SQLite database

1-way: Install SQLite database software

2-way: WITHOUT Installing SQLite database software,
            using python library sqlite3, we can create and communicate with SQLite database
"""

print("Create database and table")
print("-"*20)
# ----------------

import sqlite3

print("Creating/connecting to database 'mydb.db'")
my_db_connection = sqlite3.connect("mydb.db")

# Other database Example
# my_db_connection = mysql-connector..connect(user="root", password="<PASSWORD>", database="mydb.db", host="localhost", port="3306")
print("Done\n")

print("Create cursor object to execute queries")
my_db_cursor = my_db_connection.cursor()
print("Done\n")

print("Create table if not present")
my_sql_query = """
CREATE TABLE IF NOT EXISTS mylogtable (
IP VARCHAR(100),
DATE VARCHAR(100),
URL VARCHAR(100)
)
"""
my_db_cursor.execute(my_sql_query)
print("Done\n")

print("#"*40, end="\n\n")
################################

print("Get data from sample_data.txt file")
print("-"*20)
# ----------------

my_file_handle = open(file="sample_data.txt", mode="r")
log_file_content = my_file_handle.readlines()
my_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
################################

print("Extract IP, DATE, URL and insert into table")
print("-"*20)
# ----------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[A-Za-z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9?]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_sql_query = f"INSERT INTO MYLOGTABLE VALUES ('{ip}', '{dt}', '{url}')"
        print("Executing Query:", my_sql_query)
        my_db_cursor.execute(my_sql_query)
        print("One record inserted\n")

my_db_connection.commit()
print("All records inserted, Please check database\n")

print("#"*40, end="\n\n")
################################

print("Get data from database")
print("-"*20)
# ----------------

my_sql_query = "SELECT * FROM MYLOGTABLE"
my_db_cursor.execute(my_sql_query)
my_db_result = my_db_cursor.fetchall()
my_db_connection.close()

print(my_db_result)

print("#"*40, end="\n\n")
################################
