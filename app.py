from flask import Flask, render_template, request
from googletrans import Translator

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    text = request.form['text']
    language = request.form['language']

    translator = Translator()
    result = translator.translate(text, dest=language)

    return render_template(
        'index.html',
        translated=result.text
    )

if __name__ == '__main__':
    app.run(debug=True)