from flask import Flask, render_template, request, jsonify
from checker_logic import check_card

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/check', methods=['POST'])
def check():
    data = request.json
    if not data or 'card' not in data:
        return jsonify({"status": "error", "message": "No card provided"}), 400
        
    card = data['card']
    result = check_card(card)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
