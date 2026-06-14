from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# مهم جدًا لحل مشاكل المتصفح (OPTIONS / CORS)
CORS(app, resources={r"/*": {"origins": "*"}})

# ================= AI PREDICT =================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        ph = float(data.get("ph", 0))
        temp = float(data.get("temp", 0))
        tds = float(data.get("tds", 0))
        soil = float(data.get("soil", 0))

        # مثال بسيط (تقدر تستبدله بالموديل)
        if soil > 3000:
            crop = "Rice 🌾"
        elif ph < 6:
            crop = "Wheat 🌱"
        else:
            crop = "Corn 🌽"

        return jsonify({"crop": crop})

    except Exception as e:
        return jsonify({"error": str(e)})

# ================= CHAT =================
@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        msg = data.get("message", "")

        return jsonify({
            "reply": f"I received: {msg}"
        })

    except Exception as e:
        return jsonify({"error": str(e)})

# ================= RUN =================
if __name__ == "__main__":
    print("🔥 AI SERVER STARTED")
    app.run(host="0.0.0.0", port=5000, debug=True)