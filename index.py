#idx = dict()

from whoosh.index import create_in, open_dir
from whoosh.fields import *
from whoosh.qparser import QueryParser
import os

# define schema with title and content
schema = Schema(title=TEXT(stored=True), content=TEXT(stored=True))
        
# Create an index in the directory indexdr (the directory must already exist!)
idx = create_in("indexdir", schema)

def create_entry(writer, title, content):
    """
    title, content: string
    """
    # create schema, index and writer if does not exist yet
    if os.path.exists("indexdir"):
        idx = open_dir("indexdir") 
    else:
        # Create an index in the directory indexdr (the directory must already exist!)
        idx = create_in("indexdir", schema)
        
    

    result = retrieve_data(idx, title)

    if result:
        combined_content = result[0]["content"] + content
        writer.update_document(title=title, content=combined_content)
    else:
        writer.add_document(title=title, content=content)
        

def retrieve_data(idx,key):
    """
    idx: index.idx
    key: string

    results: results object??
    """
    # Retrieving data
    with idx.searcher() as searcher:
        # find entries with the key
        query = QueryParser("content", idx.schema).parse(key)
        results = searcher.search(query)

        hits = []

        # print all results
        for r in results:
            print(r)
            hits.append({"title": r["title"], "content": r["content"]})

        return hits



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