from flask import Flask, request, render_template
import index

app = Flask(__name__)

# if no previous search word
lastrev="none"

# render search input page
@app.route("/")
def start():
    '''
    gets user search word input
    '''
    return render_template('starttry.html')

# render search result page
@app.route("/searchwords")
def searchwords():
    """
    looks for user chosen word in index and 
    retrieves the web page it can be found on as well as text preview
    """
    # previous word if existent
    global lastrev
    # search word input
    rev = request.args['rev']
    revwords = rev
    # get links for search word from index
    result = index.retrieve_data(index.idx, revwords)
    exmpl = "not found"
    # if search word found on webpage then save link and first sentence
    if result:
        links = result[0]["url"].split("|||")
        text = result[0]["text"].split("|||")
    # else empty list
    else:
        links = []

    # links and first sentence pairs zipped for display
    exmpl = list(zip(links, text))

    resp= render_template('searchwords.html', revwords=revwords, lastrev=lastrev, links=links, exmpl=exmpl)
    lastrev=rev
    
    return resp

if __name__ == "__main__":
    app.run(debug=True)
