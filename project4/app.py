from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/", methods=["GET","POST"])
def main():
    if request.method == "POST":
        word = request.form["word"]
        count = 0
        i = 0
        while i < len(word):
            if word[i] == "a" or word[i] == "e" or word[i] == "i" or word[i] == "o" or word[i] == "u" or word[i] == "A" or word[i] == "E" or word[i] == "I" or word[i] == "O" or word[i] == "U":
                count = count + 1
            i = i + 1
        return render_template("result.html", word=word, count=count)
    return render_template("index.html")
if __name__ == "__main__":
    app.run(port=5000)