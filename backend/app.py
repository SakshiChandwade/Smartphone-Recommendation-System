import os
import sys
from flask import Flask, request, jsonify, render_template
from chatbot import get_chatbot_response
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from database import get_db_connection


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
template_dir = os.path.join(BASE_DIR, 'frontend')
static_dir = os.path.join(BASE_DIR, 'frontend', 'static')

app = Flask(
    __name__, 
    template_folder=template_dir, 
    static_folder=static_dir
)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/recommend', methods=['POST'])
def recommend():
    data = request.json
    budget_type = data.get('budget')
    max_price = data.get('price')
    brand = data.get('brand')
    min_camera = data.get('camera') # यह यूज़र द्वारा डाला गया फ़िल्टर है

    db = get_db_connection()
    query = {}

    if budget_type:
        query['budget'] = budget_type
    if max_price:
        query['price'] = {'$lte': int(max_price)}
    if brand:
        query['brand'] = {'$regex': brand, '$options': 'i'}
    if min_camera:
        # बैक कैमरा यूज़र की मांग से बड़ा या बराबर होना चाहिए
        query['back_camera'] = {'$regex': min_camera} 

    smartphones = list(db["phones"].find(query, {'_id': 0}))
    return jsonify(smartphones)
@app.route('/api/chatbot', methods=['POST'])
def chatbot_api():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'reply': 'Please type something!'}), 400
        
    # आपके chatbot.py से रिस्पॉन्स जेनरेट करना
    ai_reply = get_chatbot_response(user_message)
    
    # फ्रंटएंड 'reply' की उम्मीद कर रहा है
    return jsonify({'reply': ai_reply})

if __name__ == '__main__':
    app.run(debug=True, port=5000)