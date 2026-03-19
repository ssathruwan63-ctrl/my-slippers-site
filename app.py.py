from flask import Flask, render_template, request

app = Flask(__name__)

# සෙරෙප්පු වර්ග ටිකක් sample එකට මෙතන දාමු
slippers = [
    {"id": 1, "name": "Classic Rubber Slipper", "price": "Rs. 850", "image": "https://via.placeholder.com/150"},
    {"id": 2, "name": "Fancy Strap Slipper", "price": "Rs. 1200", "image": "https://via.placeholder.com/150"},
]

@app.route('/')
def home():
    return render_template('index.html', slippers=slippers)

@app.route('/order', methods=['POST'])
def order():
    name = request.form.get('name')
    address = request.form.get('address')
    item = request.form.get('item')
    # මෙතනදී ඇත්තටම ඩේටාබේස් එකකට සේව් කරන්න පුළුවන්. දැනට අපි print කරමු.
    print(f"New Order: {item} from {name}, Address: {address}")
    return "ස්තූතියි! ඔබේ ඇණවුම අපිට ලැබුණා. අපි ඉක්මනින්ම කතා කරන්නම්."

if __name__ == '__main__':
    app.run(debug=True)