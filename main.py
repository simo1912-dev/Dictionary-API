from flask import Flask, render_template, jsonify
import requests


app = Flask(__name__)

dictionary = {
    "sun": "The star at the center of our solar system.",
    "earth": "The third planet from the sun, our home planet.",
    "moon": "A natural satellite orbiting a planet."
}


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/api/v1/<word>")
def get_definition(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        try:
           definition = data[0]['meanings'][0]['definitions'][0]['definition']
        except (KeyError, IndexError):
            definition = "Definition not found"
    else:
        definition = "Word not found in dictionary"

    return render_template("word.html", word=word, definition=definition)


if __name__ == "__main__":
    app.run(debug=True)
