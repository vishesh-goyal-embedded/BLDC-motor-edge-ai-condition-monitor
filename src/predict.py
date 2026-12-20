from pathlib import Path
import joblib
import numpy as np
from motor_data import demo_motor_cases

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "bldc_motor_anomaly_model.joblib"
if not MODEL_PATH.exists():
    raise SystemExit("Model not found. Run 'python src/train.py' first.")

bundle = joblib.load(MODEL_PATH)
scaler, model = bundle["scaler"], bundle["model"]

print("\\nBLDC MOTOR EDGE AI CONDITION MONITOR")
print("=" * 78)
for name, values in demo_motor_cases():
    sample = np.asarray(values, dtype=float).reshape(1, -1)
    scaled = scaler.transform(sample)
    prediction = model.predict(scaled)[0]
    score = model.decision_function(scaled)[0]
    status = "ANOMALY" if prediction == -1 else "NORMAL"

    hints = []
    if values[0] > 4.8:
        hints.append("high current")
    if values[1] > 60:
        hints.append("high temperature")
    if values[2] > 0.55:
        hints.append("high vibration")
    hint = ", ".join(hints) if hints else "no threshold crossed"

    print(f"{name:28s} {status:8s} score={score:.3f} | hint: {hint}")

print("\\nSynthetic demonstration only; anomaly is not a confirmed fault diagnosis.")
