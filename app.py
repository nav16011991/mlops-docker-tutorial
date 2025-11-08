from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('./index.html')

@app.route('/greet', methods=['POST'])
def greet():
    name = request.form.get('name', 'Guest')
    return f'Hello, {name}, Welcome to this app for Docker demonstration!'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)