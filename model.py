import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle

# Load data
data = pd.read_csv("soil_sensor_dataset (1).csV")
data.columns = data.columns.str.strip()
data = data.dropna()

features = ["ph", "tds", "moisture", "temp"]
for col in features:
    data[col] = pd.to_numeric(data[col], errors="coerce")
data = data.dropna()

X = data[features]
y = data["crop"]

le = LabelEncoder()
y_enc = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc, test_size=0.2, random_state=42, stratify=y_enc
)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    max_depth=20,
    class_weight="balanced",
    n_jobs=-1
)
model.fit(X_train_s, y_train)

y_pred = model.predict(X_test_s)

print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, target_names=le.classes_, zero_division=0))

cv = cross_val_score(model, X_train_s, y_train, cv=5)
print("CV mean:", cv.mean())

imp = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)
print(imp)

pickle.dump(model, open("/mnt/user-data/outputs/crop_model.pkl", "wb"))
pickle.dump(le, open("/mnt/user-data/outputs/label_encoder.pkl", "wb"))
pickle.dump(scaler, open("/mnt/user-data/outputs/scaler.pkl", "wb"))
print("saved")