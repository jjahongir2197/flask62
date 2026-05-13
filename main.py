from flask import Flask, render_template, request, redirect
import os

app = Flask(__name__)

FILE = "notes.txt"

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        note = request.form["note"]

        with open(FILE, "a") as f:
            f.write(note + "\n")

        return redirect("/")

    notes = []

    if os.path.exists(FILE):

        with open(FILE, "r") as f:
            notes = f.readlines()

    return render_template("index.html", notes=notes)

if __name__ == "__main__":
    app.run(debug=True)
