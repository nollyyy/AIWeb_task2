from flask import Flask, request, render_template
import index

app = Flask(__name__)

lastrev="none"



@app.route("/")
def start():
    return render_template('starttry.html')

@app.route("/searchwords")
def searchwords():
    global lastrev
    rev = request.args['rev']
    revwords = rev
    result = index.retrieve_data(index.idx, revwords)
    exmpl = "not found"
    if result:
        links = result[0]["url"].split("\n")
        exmpl = result[0]["text"][:100]
    else:
        links = []
        
    #exmpl = "hi, ich bin später ein Beispielsatz."

    # links=[]
    # for revwordy in revwords:
    #     data = index.retrieve_data(index.idx,revwordy)
    #     link = [entry['content'] for entry in data]
    #     links.extend(link)
    
    resp= render_template('searchwords.html', revwords=revwords, lastrev=lastrev, links=links, exmpl=exmpl)
    lastrev=rev
    
    return resp

if __name__ == "__main__":
    app.run(debug=True)

# # list of linklists
# linklist = []
# # splitted input word list
# for word in revwords:
#     # if word in dictionary
#     if word in index.idx:
#         linklist.append(index.idx[word])
#     # if not print issue message
#     else:
#         print("there is no website to match your search sorry")
#         # render template 


# to_print_linklist = set.intersection(*(set(lst) for lst in linklist))
# # render template