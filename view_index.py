from whoosh.index import open_dir

idx = open_dir("indexdir")

with idx.searcher() as searcher:
    for doc in searcher.all_stored_fields():
        print(doc)