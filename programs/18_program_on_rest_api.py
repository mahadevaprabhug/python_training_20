"""
Python for web development

flask:
    https://pypi.org/project/Flask/
django:
    https://pypi.org/project/Django/
fastapi:
    https://pypi.org/project/fastapi/

"""

"""
web development means
- Developing websites
- Developing REST APIs
- Developing Micro Services
"""

"""
In python, we have many web development frameworks
like

flask : Small framework
    - Developing websites
    - Developing REST APIs
    - Developing Micro Services

django : Bigger framework (MVT -> Model View Template)
    - Developing websites
    - Developing REST APIs
    - Developing Micro Services

fastapi : Small framework
    - Developing REST APIs
    - Developing Micro Services

many more
"""

"""
We will discuss,
how to create REST-API using flask-framework
"""

"""
web-server:
    - we need web server to run any web application.
    
    - flask framework is having builtin-web-server, this we can use for development purpose
        not production deployment
    
    - Few production web servers:
        https://wsgi.readthedocs.io/en/latest/servers.html
"""

"""
Example to understand the term 'REST-API':

    Suppose, we want to provide access to our database with others/public
    then how we can provide access to our database with others/public?

    OPTION-1: we can create separate credentials like username, password etc
    with restricted permission and we can share.
    
        This OPTION-1, is very much limited, may be it is fine within organization
"""

"""
We got 2 solutions

1) SOAP: Simple Object Access Protocol
2) REST: REpresentational State Transfer


Both are called architectures/designs/styles

Both tells to introduce one MAIN-DOOR/INTERFACE to your application/db
                like
our-db/our-application  <-- INTERFACE -->  others/public
This INTERFACE is also called APPLICATION PROGRAMMING INTERFACE (API)

If we develop using SOAP architecture then SOAP-API
If we develop using REST architecture then REST-API
"""

"""
REST came after SOAP
- REST is popular
- REST is easy to implement and manage
"""

"""
Many frameworks in python, 
including
-flask
-django
-fastapi

already implemented REST architecture. 
We just need to know how to create REST-API using flask. 
"""

"""
Suppose, we want to provide complete-access/full-access to our database.
then what is the meaning of complete-access/full-access?

which means,

providing access to CREATE new record in our database
providing access to READ existing records in our database
providing access to UPDATE existing record in our database (Entire Row Update)
providing access to PARTIAL UPDATE record in our database (Update few fields in the row like update only phone number etc)
providing access to DELETE existing records in our database
"""

"""
HTTP world wide standards, in that 
we have something HTTP METHODS (GET/POST/PUT/PATCH/DELETE)

POST:        providing access to CREATE new record in our database
GET:           providing access to READ existing records in our database
PUT:           providing access to UPDATE existing record in our database (Entire Row Update)
PATCH:       providing access to PARTIAL UPDATE record in our database (Update few fields in the row like update only phone number etc)
DELETE:     providing access to DELETE existing records in our database
"""

"""
Decide URL/END-POINT which we are planning to share with others

1) API-1 END-POINT : http://127.0.0.1:5000/restapi1
2) API-2 END-POINT : http://127.0.0.1:5000/restapi2
3) API-3 END-POINT : http://127.0.0.1:5000/restapi3 

"""

# ----------------
# Create App
# ----------------
import flask
my_rest_api_app = flask.Flask("MyRestAPIApp")
################################

# ----------------
# END-POINT-1: http://127.0.0.1:5000/restapi1 mapped to route("/restapi1")
# ----------------
@my_rest_api_app.route("/restapi1", methods=["GET"])
def my_rest_api_1_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("select * from mylogtable")
    my_db_result = my_db_cursor.fetchall()
    return flask.jsonify(my_db_result)
################################

# ----------------
# END-POINT-2: http://127.0.0.1:5000/restapi2 mapped to route("/restapi2")
# ----------------
@my_rest_api_app.route("/restapi2", methods=["GET"])
def my_rest_api_2_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()
    my_db_cursor.execute("select * from web_scraping_data_table")
    my_db_result = my_db_cursor.fetchall()
    return flask.jsonify(my_db_result)
################################

# ----------------
# END-POINT-3: http://127.0.0.1:5000/restapi3 mapped to route("/restapi3")
# ----------------
@my_rest_api_app.route("/restapi3", methods=["GET"])
def my_rest_api_3_function():
    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_db_cursor = my_db_connection.cursor()

    my_db_cursor.execute("select * from web_scraping_data_table")
    my_db_result_1 = my_db_cursor.fetchall()

    my_db_cursor.execute("select * from mylogtable")
    my_db_result_2 = my_db_cursor.fetchall()

    my_dictionary = {"Log Data": my_db_result_2, "Web Scraping Data": my_db_result_1}

    return flask.jsonify(my_dictionary)
################################

# ----------------
# Run builtin server
# ----------------
my_rest_api_app.run() # default host: 127.0.0.1. port=5000
################################
