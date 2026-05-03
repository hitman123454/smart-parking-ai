from flask import Flask, render_template, request, jsonify
from model import predict_parking
from chatbot import ask_chatbot

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    hour = int(request.form['hour'])
    result = predict_parking(hour)
    return jsonify({'available_slots': result})

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.form['message']
    reply = ask_chatbot(user_msg)
    return jsonify({'response': reply})

if __name__ == '__main__':
    app.run(debug=True)