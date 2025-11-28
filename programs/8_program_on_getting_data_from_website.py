"""
Get data from website and print
"""

print("Get data from website and print")
print("-"*20)
# ----------------

import requests

response = requests.get("http://www.python.org")
website_content = response.text
print(website_content)

print("#"*40, end="\n\n")
################################
