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
from urllib.parse import urldefrag, urljoin, urlparse
import index


# where to start crawling and the root_domain so we can stay on the same server
root = "http://info.cern.ch/hypertext/WWW/TheProject.html"
root_domain = urlparse(root).hostname

# visited list
vis_list = []

agenda = [root] # what to crawl next

#count = 0

# aha es macht also einen stack
while agenda and len(vis_list)<1:
    url = agenda.pop()

    # check if the url has been visited already and if still on server??
    if url not in vis_list:

        # get the content (here because it always stopped completely when it could not connect)
        try:
            r = requests.get(
                url,
                headers={"User-Agent": "AIWebPageCheck/1.0"},
                timeout=15,
            )

            r.raise_for_status()

        except requests.exceptions.RequestException as e:
            print(f"Could not access {url}: {e}")
            continue

        # Check the status code and skip if not 200 (200 = successful)
        print("Get", r.status_code, r.url)
        if r.status_code != 200:
            continue

        content_type = r.headers.get("Content-Type", "")
        if "text/html" not in content_type.lower():
            continue

        # Parse the page and find all links
        soup = BeautifulSoup(r.content, "html.parser")

        for link in soup.select("a[href]"):
                
            # Get the absolute URL of the link, and remove any fragment (the part after #)
            target, _ = urldefrag(urljoin(r.url, link["href"]))

            # get domain of target so we can stay on same server
            target_domain = urlparse(target).hostname

            if target_domain == root_domain:
                print("Found ", target)

                # add the links to agenda stack
                agenda.append(target)   

        # analyse and update index
        p_list = soup.find_all('p')
        p_list = [element.get_text(" ", strip=True) for element in p_list]
        text = soup.get_text(" ",strip=True)
        keys = text.lower().split()


        # also iwie muss man noch zugreifen mit whoosh und das alles checken lol, 
        # vielleicht auch noch eine funktion in index um einträge zu checken? nicht nur zu receiven
        for key in keys:
            # create a writer for whoosh
            writer = index.idx.writer()
            index.create_entry(writer, key, target, "\n".join(p_list))

        # update visited list with url
        vis_list.append(url)


# check check check
print(len(vis_list))
#print(len(index.idx))
#d2 = dict(list(index.idx.items())[:3])
#print(d2)
print("yuhuuu")

#(target_domain == root_domain or 