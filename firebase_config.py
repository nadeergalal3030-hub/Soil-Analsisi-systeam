import firebase_admin
from firebase_admin import credentials, db
import numpy as np
from tensorflow.keras.models import load_model

# تحميل الموديل
model = load_model("model.h5")

# ربط Firebase
cred = credentials.Certificate("serviceAccountKey.json")

firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://agriculture-project-50082-default-rtdb.firebaseio.com/'
})

ref = db.reference("/SoilAnalysis")
data = ref.get()

print(data)