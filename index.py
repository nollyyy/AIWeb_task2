from whoosh.index import create_in, open_dir
from whoosh.fields import *
from whoosh.qparser import QueryParser
import os

# define schema with unique keys, urls and content previews
schema = Schema(key=ID(stored=True, unique=True), url=TEXT(stored=True), text=TEXT(stored=True))
        
# Create an index in the directory indexdr if it does not exist yet(the directory must already exist!)
if os.path.exists("indexdir"):
    idx = open_dir("indexdir")
else:
    os.mkdir("indexdir")
    idx = create_in("indexdir", schema)

def create_entry(writer, key, url, text):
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
    # create index if does not exist yet
    if os.path.exists("indexdir"):
        idx = open_dir("indexdir") 
    else:
        # Create an index in the directory indexdr (the directory must already exist!)
        idx = create_in("indexdir", schema)
        
    # get the url(s) for a given key
    result = retrieve_data(idx, key)

    # if there is a url already, combine them and add that to the key, if not make a new entry for that key
    if result:
        # split the existing urls at \n
        old_urls = result[0]["url"].split("|||")
        old_texts = result[0]["text"].split("|||")

        # also check if the new url was already added to this key
        if url not in old_urls:
            old_urls.append(url)
            old_texts.append(text)

        # join the urls with \n
        combined_urls = "|||".join(old_urls)
        combined_texts = "|||".join(old_texts)
        

        writer.update_document(key=key, url=combined_urls, text=combined_texts)
        writer.commit()
    else:
        writer.add_document(key=key, url=url, text=text)
        writer.commit()
        

def retrieve_data(idx, key):
    """
    Get the stored urls for a given key.

    Input:
        idx: index object
        key: string

    Return: 
        hits: list of hits
    """
    # Retrieving data of a key with a searcher
    with idx.searcher() as searcher:
        # find entries with the key
        query = QueryParser("key", idx.schema).parse(key)
        results = searcher.search(query)

        hits = []

        # add the results to hits
        for r in results:
            hits.append({"key": r["key"], "url": r["url"], "text": r["text"]})

        return hits

