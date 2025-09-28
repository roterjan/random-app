from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

# List of activities to choose from
items = ["Watch a movie", "Go for a walk", "Do yoga", "Start a new series", "Go to a restaurant", "Workout"]

# Route for the homepage
@app.route('/')
def home():
    return render_template("index.html")

# API route to return a random activity
@app.route("/random")
def get_random_item():
    choice = random.choice(items)
    return jsonify({"item": choice})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=8000)