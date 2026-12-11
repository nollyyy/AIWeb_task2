import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse
import index


# where to start crawling and the root domain so we can stay on the same server
root = "http://info.cern.ch/hypertext/WWW/TheProject.html"
root_domain = urlparse(root).hostname

# list of visited urls
vis_list = []

# a stack that decides what to crawl next, initialized with the root
agenda = [root] 

# loop while there are still urls in agenda AND a safety stop
while agenda and len(vis_list)<2:
    # take the first url
    url = agenda.pop()
    p_list = []

    # check if the url has been visited already
    if url not in vis_list:

        # get the content (if it is possible to access, if not then skip)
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

        # filters only for html
        content_type = r.headers.get("Content-Type", "")
        if "text/html" not in content_type.lower():
            continue

        # Parse the page and find all links
        soup = BeautifulSoup(r.content, "html.parser")

        # go through each link
        for link in soup.select("a[href]"):
                
            # Get the absolute URL of the link, and remove any fragment (the part after #)
            target, _ = urldefrag(urljoin(r.url, link["href"]))

            # check if we are still on same server
            target_domain = urlparse(target).hostname
            if target_domain == root_domain:
                print("Found ", target)

                # add the link to agenda
                agenda.append(target)   

        para = soup.find('p')

        if para == None:
            para = "..."
        else:
            para = para.get_text(" ", strip=True)[:100] + ("...")
        #p_list.append(para)

        # get the keys
        text = soup.get_text(" ",strip=True)
        keys = text.lower().split()
        count = 0

        for key in keys:
            # create a writer for whoosh and add keys with urls to index
            writer = index.idx.writer()
            index.create_entry(writer, key, url, para)
            count += 1

        # update visited list with url
        vis_list.append(url)


# check check check
print("Number of visited pages: ", len(vis_list))