from flask import Flask, request, jsonify
from flask_cors import CORS
import firebase_admin
from firebase_admin import credentials, db
import pickle
import numpy as np
import time
import threading

# ================= MODEL =================
model = pickle.load(open("crop_model.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))

# ================= CHATBOT =================
from similarity import load_data, prepare_data, get_response

chat_data = load_data()
X_chat, questions = prepare_data(chat_data)

# ================= FIREBASE =================
cred = credentials.Certificate("serviceAccountKey.json")

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred, {
        "databaseURL": "https://agriculture-project-50082-default-rtdb.firebaseio.com/"
    })

ref = db.reference("/SoilAnalysis")

# ================= FLASK =================
app = Flask(__name__)
CORS(app)

# ================= HOME =================
@app.route("/")
def home():
    return "🔥 AI SERVER WORKING"

# ================= PREDICT API =================
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        X = np.array([[
            float(data["ph"]),
            float(data["tds"]),
            float(data["soil"]),
            float(data["temperature"])
        ]])

        pred = model.predict(X)
        crop = le.inverse_transform(pred)[0]

        ref.update({
            "result": crop
        })

        return jsonify({
            "status": "success",
            "crop": crop
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e)
        })

# ================= CHAT API =================
@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json.get("message", "")

        reply = get_response(user_input, chat_data, X_chat, questions)

        return jsonify({
            "reply": reply
        })

    except Exception as e:
        return jsonify({
            "reply": str(e)
        })

# ================= FIREBASE MONITOR =================
def monitor_firebase():
    last_data = None

    print("🔥 Firebase Monitor Started...")

    while True:
        data = ref.get()

        if data and data != last_data:
            print("\n==============================")
            print("📡 NEW DATA FROM FIREBASE")

            print("🌡 ph:", data.get("ph"))
            print("💧 tds:", data.get("tds"))
            print("🌱 soil:", data.get("soil"))
            print("🌡 temperature:", data.get("temperature"))

            try:
                X = np.array([[
                    float(data["ph"]),
                    float(data["tds"]),
                    float(data["soil"]),
                    float(data["temperature"])
                ]])

                pred = model.predict(X)
                crop = le.inverse_transform(pred)[0]

                print("🌾 PREDICTED CROP:", crop)

                ref.update({
                    "result": crop
                })

            except Exception as e:
                print("❌ ERROR:", e)

            print("==============================\n")

            last_data = data

        time.sleep(3)

# ================= RUN SERVER =================
if __name__ == "__main__":
    print("🔥 AI SERVER STARTED")

    thread = threading.Thread(target=monitor_firebase)
    thread.daemon = True
    thread.start()

    app.run(host="0.0.0.0", port=5000, debug=False)