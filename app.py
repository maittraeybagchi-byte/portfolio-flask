from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    message = request.form['message']
    print(f"Message from {name}: {message}")
    return "Thank you for contacting!"

if __name__ == '__main__':
    app.run(debug=True)