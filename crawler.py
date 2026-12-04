"""
Create a `crawler.py` file and define the skeleton of the crawling algorithm:
Crawl (=get and parse) all HTML pages on a certain server
that can directly or indirectly be reached from a start URL
by following links on the pages.
Do not follow links to URLs on other servers and only process HTML responses.
Test the crawler with a simple website, e.g., https://info.cern.ch/hypertext/WWW/TheProject.html
"""

# Crawling algorithm

# Initialize stack with start URL
# While stack is not empty:
    # Pop first URL
    # If not visited recently:
        # Get the content
        # Analyse it and updates the index
        # Analyse it, find links to other websites and add links to stack (push)
        # Update visited lst



import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin

# where to start crawling
root = "https://www.uni-osnabrueck.de/fb8/en/ikw"

agenda = [root] # what to crawl next

while agenda:
    url = agenda.pop()

    # Get the page
    r = requests.get(
        url,
        headers={"User-Agent": "AIWebPageCheck/1.0"},
        timeout=15,
    )

    # Check the status code and skip if not 200 OK
    print("Get", r.status_code, r.url)
    if r.status_code != 200:
        continue
    
    # Parse the page and find all links
    soup = BeautifulSoup(r.content, "html.parser")
    for link in soup.select("a[href]"):

        # Get the absolute URL of the link, and remove any fragment (the part after #)
        target, _ = urldefrag(urljoin(r.url, link["href"]))
        if (target == root or target.startswith(root + "/")):
            print("Found ", target)

