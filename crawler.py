"""
Create a `crawler.py` file and define the skeleton of the crawling algorithm:
Crawl (=get and parse) all HTML pages on a certain server
that can directly or indirectly be reached from a start URL
by following links on the pages.
Do not follow links to URLs on other servers and only process HTML responses.
Test the crawler with a simple website, e.g., https://info.cern.ch/hypertext/WWW/TheProject.html
"""

# Crawling algorithm

# Initialize stack with start URL d
# While stack is not empty: d
    # Pop first URL d
    # If not visited recently:
        # Get the content
        # Analyse it and updates the index
        # Analyse it, find links to other websites and add links to stack (push)
        # Update visited lst


import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin
import index

# where to start crawling
root = "http://info.cern.ch/hypertext/WWW/TheProject.html"

# visited list
vis_list = []

agenda = [root] # what to crawl next

# aha es macht also einen stack
while agenda:
    url = agenda.pop()

    # check if the url has been visited already
    if url not in vis_list:

        # get the content 
        r = requests.get(
            url,
            headers={"User-Agent": "AIWebPageCheck/1.0"},
            timeout=15,
        )

        print(r)

        # Check the status code and skip if not 200 (200 = successful)
        print("Get", r.status_code, r.url)
        if r.status_code != 200:
            continue

        # analyse and update index
        index.idx.update(r)

        # Parse the page and find all links
        soup = BeautifulSoup(r.content, "html.parser")

        for link in soup.select("a[href]"):
        
            # Get the absolute URL of the link, and remove any fragment (the part after #)
            target, _ = urldefrag(urljoin(r.url, link["href"]))
            if (target == root or target.startswith(root + "/")):
                print("Found ", target)

            # add the links to agenda stack
            agenda.add(target)

        # update visited list with url
        list.add(url)


#print(index.idx)

        