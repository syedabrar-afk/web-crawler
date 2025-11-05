#Web crawler

#Algorithm -
#1. Start
#2. Get the base url as input
#3. Make a get request to the base url and store all the links in a map.
#4. Put all links in a queue
#5. Make request to all the links till the queue becomes empty

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.cybersecurityworks.com"

def print_dict(d):
    for k,v in d.items():
        print(f"{k} : {v}")

def make_request(url = BASE_URL):
    print(f"Making request to {url} ...")
    response = requests.get(url)
    return (response.status_code, response.text)

def extract_links(content):
    parsed_content = BeautifulSoup(content, "html.parser")
    names_links_map = {}
    for link in parsed_content.find_all("a"):
        names_links_map[link.get_text()] = link.get("href")
    return names_links_map

status_code, content = make_request()
names_links_map = extract_links(content)
print(f"Extracted {len(names_links_map)} links from {BASE_URL}:\n")

unvisited_queue = list(names_links_map.keys())

while len(unvisited_queue) != 0:
    current_key = unvisited_queue.pop(0)
    current_link = names_links_map.get(current_key)

    print("\n<<<<<<<<<< ------------------------ >>>>>>>>>>>>>>>>>>")
    status_code, content = make_request(BASE_URL + current_link)
    print(f"Name: {current_key}")
    print(f"Child Link: {current_link}")
    print(f"Status Code: {status_code}")    
    





