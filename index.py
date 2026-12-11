#idx = dict()

from whoosh.index import create_in, open_dir
from whoosh.fields import *
from whoosh.qparser import QueryParser
import os

# define schema with title and content
schema = Schema(key=ID(stored=True, unique=True), url=TEXT(stored=True), text=TEXT(stored=True))
        
# Create an index in the directory indexdr (the directory must already exist!)
#idx = create_in("indexdir", schema)
if os.path.exists("indexdir"):
    idx = open_dir("indexdir")
else:
    os.mkdir("indexdir")
    idx = create_in("indexdir", schema)

def create_entry(writer, key, url, text):
    """
    title, content: string
    """
    # create schema, index and writer if does not exist yet
    if os.path.exists("indexdir"):
        idx = open_dir("indexdir") 
    else:
        # Create an index in the directory indexdr (the directory must already exist!)
        idx = create_in("indexdir", schema)
        
    # get the url(s) for a given key
    result = retrieve_data(idx, key)

    # if there is a url already, combine them and add that to the key, if not make a new entry for that key
    if result:
        old_urls = result[0]["url"].split("\n")

        if url not in old_urls:
            old_urls.append(url)

        combined_urls = "\n".join(old_urls)

        writer.update_document(key=key, url=combined_urls, text=text)
        writer.commit()
    else:
        writer.add_document(key=key, url=url, text=text)
        writer.commit()
        

def retrieve_data(idx, key):
    """
    Get the stored urls for a given key.

    Input:
        idx: index.idx
        key: string

    Return: 
        results object??
    """
    # Retrieving data with a searcher
    with idx.searcher() as searcher:
        # find entries with the key
        query = QueryParser("key", idx.schema).parse(key)
        results = searcher.search(query)

        hits = []

        # print all results and add them to hits
        for r in results:
            #print(r)
            hits.append({"key": r["key"], "url": r["url"], "text": r["text"]})

        return hits

with idx.searcher() as searcher:
    for doc in searcher.documents():
        print(doc)

"""# now let's add some texts (=documents)
writer.add_document(title=u"First document", content=u"This is the first document we've added!")
writer.add_document(title=u"Second document", content=u"The second one is even more interesting!")
writer.add_document(title=u"Songtext", content=u"Music was my first love and it will be the last")"""

"""# write the index to the disk
writer.commit()

# Retrieving data
from whoosh.qparser import QueryParser
with idx.searcher() as searcher:
    # find entries with the words 'first' AND 'last'
    query = QueryParser("content", idx.schema).parse("first last")
    results = searcher.search(query)

    # print all results
    for r in results:
        print(r)

print(schema) """  