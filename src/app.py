from flask import Flask, render_template
from flask import request

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>Enter your name after \'/\' in path <br> Example: .../path/your_name </h1>'

@app.route('/<name>')
def user(name):
    return render_template('index.html', name = name)

if (__name__ == '__main__'):
    app.run(debug = True)