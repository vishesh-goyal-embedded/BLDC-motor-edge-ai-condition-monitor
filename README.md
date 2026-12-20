# BLDC Motor Edge AI Condition Monitor

A compact Edge AI prototype for monitoring BLDC motor condition using motor current, casing temperature and vibration RMS. A lightweight Isolation Forest learns a baseline of normal operation and flags unusual readings.

## Quick start

Requires Python 3.9 or newer.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python src/train.py
python src/predict.py
```

The training script generates the model under `models/`; the generated model is excluded from Git.

## Signals

| Feature | Unit | Example sensing method |
|---|---|---|
| Motor current | A | Hall-effect current sensor |
| Casing temperature | °C | NTC or digital temperature sensor |
| Vibration RMS | g | MEMS accelerometer |

## Architecture

Sensor readings -> feature scaling -> Isolation Forest -> anomaly score -> threshold-based diagnostic hint.

## Limitations and safety

- Dataset is synthetic and demonstrates the ML workflow only.
- Inference runs on a computer; this is not yet deployed on ESP32 or STM32.
- An anomaly is not a confirmed physical fault diagnosis.
- This is not a validated motor-protection or predictive-maintenance system.
- Use appropriate isolation and protection when working around motor drives and mains circuitry.
- Validate using real, labelled data before making reliability claims.

## Next steps

1. Collect labelled readings from a low-voltage BLDC test bench.
2. Capture data across multiple speed and load points.
3. Add vibration features such as peak, crest factor and FFT bands.
4. Benchmark latency and memory on an ESP32-S3 or STM32 target.
5. Evaluate a microcontroller-compatible inference runtime.

## Additional project: Smart Refrigerator Food Spoilage Monitor

An experimental SGP41-based project exploring whether VOC/NOx gas-pattern changes, combined with temperature and humidity, can provide an indication that stored food should be inspected. This is a research prototype concept, not a validated food-safety detector.

- [Project overview and development roadmap](projects/smart-fridge-spoilage-monitor/README.md)
- [Firmware bring-up plan](projects/smart-fridge-spoilage-monitor/firmware/README.md)
- [Dataset collection protocol](projects/smart-fridge-spoilage-monitor/data/README.md)
