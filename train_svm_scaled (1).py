import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle

# 1- Load dataset
data = pd.read_csv(
    "soil_sensor_dataset (1).csv",
    header=0,
    names=["ph2", "ph", "tds", "moisture", "temp", "crop"]
)

# 2- Features & Label
X = data[['ph', 'tds', 'moisture', 'temp']]
y = data['crop']

# 3- Encode labels
le = LabelEncoder()
y = le.fit_transform(y)

# 4- Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 4.5- Scale features (important for SVM)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 5- Create SVM Model
model = SVC(
    kernel='rbf'
)

# 6- Train Model
model.fit(X_train, y_train)

# 7- Test / Predict
y_pred = model.predict(X_test)

# 8- Accuracy
acc = accuracy_score(y_test, y_pred)
print("Accuracy:", acc)

# 9- Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=le.classes_))

# 10- Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 11- Save Model
pickle.dump(
    model,
    open("crop_model_svm.pkl", "wb")
)

# 12- Save Label Encoder
pickle.dump(
    le,
    open("label_encoder_svm.pkl", "wb")
)

# 13- Save Scaler
pickle.dump(
    scaler,
    open("scaler_svm.pkl", "wb")
)

print("\nSVM Model Saved Successfully!")
