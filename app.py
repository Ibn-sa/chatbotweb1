from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Simple chatbot responses
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you today?"],
    "how are you": ["I'm just a bot, but I'm functioning well!", "I'm doing great, thanks for asking!"],
    "bye": ["Goodbye!", "See you later!", "Have a great day!"]
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "I'm still learning! Could you rephrase that?"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    bot_response = get_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)
