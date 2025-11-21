import spacy
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)
llm = spacy.load("en_core_web_lg")
@app.route("/")
def index():

    return render_template('index.html',)

@app.route("/api/semantix/", methods=['GET', 'POST'])
def api():


    secret_word = "car"

    tokenized_secret_word = llm(secret_word)

    data = request.get_json()
    word = data.get("word")

    if not word:
        return jsonify({
            "status": "error",
            "message": "Please enter a word"
        })

    if word == secret_word:
        similarity = 1
    else:
        tokenized_word = llm(word)
        similarity = tokenized_word.similarity(tokenized_secret_word)

    if similarity >= 1:
        return jsonify({
            "message": "You won !",
            "similarity": round(similarity * 100),
            "word": word,
        })
    else:
        print("You are close by :")
        print(similarity * 100)
        return jsonify({
            "message": "You are close by :",
            "similarity": round(similarity * 100),
            "word": word,
        })
#    given_word = input("What is my secret word ?")

    #if given_word == secret_word:
    #    similarity = 1
    #else:
    #    tokenized_given_word = llm(given_word)
    #    similarity = tokenized_given_word.similarity(tokenized_secret_word)

    #if similarity >= 1:
    #    print("You won !")
    #else:
    #    print("You are close by :")
    #    print(similarity * 100)


    #return jsonify()
app.run(debug=True)


