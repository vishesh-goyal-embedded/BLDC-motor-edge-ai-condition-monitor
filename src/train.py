from pathlib import Path
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from motor_data import FEATURES, generate_normal_motor_data

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

X = generate_normal_motor_data()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = IsolationForest(n_estimators=120, contamination=0.05, random_state=42)
model.fit(X_scaled)

model_path = MODEL_DIR / "bldc_motor_anomaly_model.joblib"
joblib.dump({"scaler": scaler, "model": model, "features": FEATURES}, model_path)
print("Training complete")
print(f"Training samples: {len(X)}")
print(f"Model saved to: {model_path}")
