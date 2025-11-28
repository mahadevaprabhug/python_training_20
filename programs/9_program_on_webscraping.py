"""
Webscraping using beautifulsoup4 library

requests library:
    https://pypi.org/project/requests/

beautifulsoup4 library:
    https://pypi.org/project/beautifulsoup4/
"""

"""
Problem Statement:

1. Get script tag details
2. title tag text
3. Get top menu items
4. Get all paragraphs
5. Get all links

then produce json file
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

print("Create object of beautifulsoup class and store website_content")
print("-"*20)
# ----------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(website_content, "html.parser")
print(soup)

print("#"*40, end="\n\n")
################################

print("Entire website content")
print("-"*20)
# ----------------

entire_website_content = soup.get_text()
print(entire_website_content)

print("#"*40, end="\n\n")
################################

print("1st script tag in entire website")
print("-"*20)
# ----------------

print(soup.script)
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>

print("#"*40, end="\n\n")
################################

print("1st script tag in head tag")
print("-"*20)
# ----------------

print(soup.head.script)
# <script data-domain="python.org" defer="" src="https://analytics.python.org/js/script.outbound-links.js"></script>

print("#"*40, end="\n\n")
################################

print("Get script tag attributes")
print("-"*20)
# ----------------

script_tag_attributes = soup.head.script.attrs
print(script_tag_attributes)

print("#"*40, end="\n\n")
################################

print("Title tag")
print("-"*20)
# ----------------

title_tag = soup.title
print(title_tag)
# <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
################################

print("Title tag text")
print("-"*20)
# ----------------

title_tag_text = soup.title.text
print(title_tag_text)
# Welcome to Python.org

print("#"*40, end="\n\n")
################################

print("Get top menu items: PART-1")
print("-"*20)
# ----------------

top_menu_tag =soup.body.div
print(top_menu_tag)

print("#"*40, end="\n\n")
################################

print("Get top menu items: PART-2")
print("-"*20)
# ----------------

top_menu_tag =top_menu_tag.find(id="top")
print(top_menu_tag)

print("#"*40, end="\n\n")
################################

print("Get top menu items: PART-3")
print("-"*20)
# ----------------

top_menu_tag =top_menu_tag.ul
print(top_menu_tag)

print("#"*40, end="\n\n")
################################

print("Get top menu items: PART-4")
print("-"*20)
# ----------------

all_anchor_tags = top_menu_tag.find_all("a")
print(all_anchor_tags)

print("#"*40, end="\n\n")
################################

print("Get top menu items: FINAL")
print("-"*20)
# ----------------

menu_items = [each_a_tag.text    for each_a_tag in all_anchor_tags]
print(menu_items)

print("#"*40, end="\n\n")
################################

print("Get all paragraph_tags: PART-1")
print("-"*20)
# ----------------

all_paragraph_tags = soup.find_all("p")
print(all_paragraph_tags)

print("#"*40, end="\n\n")
################################

print("Get all paragraph content: PART-2")
print("-"*20)
# ----------------

all_paragraphs = [each_p_tag.text for each_p_tag in all_paragraph_tags]
print(all_paragraphs)

print("#"*40, end="\n\n")
################################

print("Get all anchor tags: PART-1")
print("-"*20)
# ----------------

all_anchor_tags = soup.find_all("a")
print(all_anchor_tags)

print("#"*40, end="\n\n")
################################

print("Get all anchor tags: PART-2")
print("-"*20)
# ----------------

all_urls = [each_a_tag.get("href") for each_a_tag in all_anchor_tags]
print(all_urls)

print("#"*40, end="\n\n")
################################

print("Get all anchor tags: FINAL")
print("-"*20)
# ----------------

all_urls = [each_url  for each_url in all_urls  if each_url.startswith("http")]
print(all_urls)

print("#"*40, end="\n\n")
################################


print("Making dictionary")
print("-"*20)
# ----------------

my_dictionary = {

"script_tag_attributes" : script_tag_attributes,
    "title_tag_text" : title_tag_text,
    "menu_items": menu_items,
    "all_paragraphs": all_paragraphs,
    "all_urls": all_urls
}
print(my_dictionary)

print("#"*40, end="\n\n")
################################


print("Create web_scraping_data.json file")
print("-"*20)
# ----------------

my_file_handle = open(file="web_scraping_data.json", mode="w")

import json
json.dump(my_dictionary, my_file_handle)
my_file_handle.close()

print("Created web_scraping_data.json file, Please check the file")

print("#"*40, end="\n\n")
################################
