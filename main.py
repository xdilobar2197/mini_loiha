# mini_loiha

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')

def home():
    title = 'Helloo'
    return render_template('index_html', title=title)


@app.route('/phones')

def phone():
    model = 'iphon17promax'
    return render_template('phones.html', model=model)


@app.route('/contact')

def contacts():
    contact1 = '999999999999'
    return render_template('contact.html', contact1=contact1)

if __name__ == '__main__':
    app.run(debug=True)
