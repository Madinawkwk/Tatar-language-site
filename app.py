from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def main_page():
    return render_template('index.html')

@app.route('/first_lesson_page')
def first_lesson():
    return render_template('firstlesson.html')

@app.route('/second_lesson_page')
def second_lesson():
    return render_template('secondlesson.html')

if __name__ == '__main__':
    app.run(debug=True)