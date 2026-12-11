# Search Engine

Our Search Engine uses Whoosh and Beautiful Soup to crawl and index the web. The user can type in a random search word and is presented with links to all the websites that include it.

## Installation

Use pip to install flask, whoosh, BeautifulSoup4 and requests.

## Usage

1. Run crawler.py
    - In line 18: change max urls crawled (len(vis_list)) or delete completely
2. Run myfirstwebappfr.py.

In case of problems try to delete "indexdir" from files and let it rebuild.

## Functions

**create_entry(writer, key, url, text):**
    
    """
    Creates a new entry if the key is not yet in the index, else it adds the url to the existing entry

    Input:
        writer: IndexWriter object
        key: string
        url: string
        text: string

    Returns:
        None
    """

**retrieve_data(idx, key):**
    
    """
    Get the stored urls for a given key.

    Input:
        idx: index object
        key: string

    Return: 
        hits: list of hits
    """
