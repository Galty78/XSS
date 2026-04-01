# TODO: Zde bude opravený Flask kód po získání originálu
from flask import Flask, render_template, request, make_response, session

app = Flask(__name__)
app.secret_key = "super-secret-key-change-me"

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
