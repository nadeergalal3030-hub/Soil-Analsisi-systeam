import pickle
import pandas as pd

#  تحميل البيبانات
model = pickle.load(open("crop_model-1.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))
scaler = pickle.load(open("scaler-3.pkl", "rb"))

# بيانات تجربة 
sample = pd.DataFrame([[6.8, 350, 45, 26]],
                       columns=['ph', 'tds', 'moisture', 'temp'])

# تطبيق نفس الـ scaling
sample_scaled = scaler.transform(sample)

# توقع
prediction = model.predict(sample_scaled)

# تحويل النتيجة
result = le.inverse_transform(prediction)

print("Predicted Crop:", result[0])