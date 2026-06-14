import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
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

# 5- Create KNN Model
model = KNeighborsClassifier(
    n_neighbors=5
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
    open("crop_model_knn.pkl", "wb")
)

# 12- Save Label Encoder
pickle.dump(
    le,
    open("label_encoder_knn.pkl", "wb")
)

print("\nKNN Model Saved Successfully!")
