import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
import joblib

# Load dataset
df = pd.read_csv("epds_synthetic_dataset.csv")

# Select features (Q1–Q10) and target (Risk_Level)
X = df[[f"Q{i}" for i in range(1, 11)]]
y = df["Risk_Level"]

# Encode target labels (Low, Mild, Moderate, High)
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Split into training and testing sets (80/20)
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

# Train a Random Forest classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
print("Classification Report:\n")
print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))

# Save the model and label encoder
joblib.dump(model, "final_epds_rf_model.pkl")
joblib.dump(label_encoder, "final_label_encoder.pkl")
print("\nModel saved as final_epds_rf_model.pkl")
print("Label encoder saved as final_label_encoder.pkl")