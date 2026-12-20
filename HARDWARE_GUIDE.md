# Hardware Guide — BLDC Motor Edge AI Condition Monitor

This guide describes an optional hardware demonstrator for extending the software prototype to real BLDC motor measurements.

## 1. Is hardware required?

No hardware is required for the current prototype. It runs on a laptop/PC using synthetic motor readings. The hardware below is for a future real-world data acquisition and edge-inference version.

## 2. Suggested prototype hardware

| Component | Suggested option | Purpose | Indicative India cost |
|---|---|---|---:|
| Microcontroller | ESP32 DevKit | Sensor acquisition, preprocessing, Wi-Fi and lightweight inference | ₹400–700 |
| Current sensor | INA219 for suitable low-voltage DC measurements; appropriately rated Hall-effect sensor for higher current | Motor current measurement | ₹200–800 |
| Vibration sensor | MPU6050 | Basic vibration/acceleration measurement | ₹150–300 |
| Temperature sensor | DS18B20 | Motor casing temperature | ₹150–300 |
| Motor and driver | 12 V BLDC motor with compatible driver | Low-voltage test platform | ₹800–1,500 |
| Power, wiring and mounting | Suitable regulated supply, connectors and enclosure | Safe and reliable setup | ₹500–800 |

**Indicative total:** approximately ₹2,200–4,400. These are rough planning estimates, not verified current retail prices. Costs vary by supplier and motor/driver specification.

### Sensor selection notes

- INA219 is suitable only within its voltage and current ratings and is not a universal motor-current sensor. For higher current or electrically noisy systems, select a suitably rated Hall-effect sensor and design the signal conditioning accordingly.
- MPU6050 is adequate for a basic demonstrator. Its noise, bandwidth, mounting and sampling limitations make it less suitable for industrial bearing-fault analysis. A suitable industrial accelerometer is preferable for serious condition monitoring.
- DS18B20 can measure casing temperature when properly mounted and thermally coupled. Consider sensor response time and mounting repeatability.

## 3. Proposed architecture

```text
       12 V BLDC motor + compatible driver
             |        |        |
          Current  Vibration  Temperature
           sensor   sensor     sensor
             \        |        /
              \       |       /
               ESP32 acquisition
                       |
             Filtering / feature extraction
                       |
             Lightweight anomaly inference
                       |
                Wi-Fi / serial link
                       |
             PC dashboard / data logger
```

The ESP32 acquires sensor readings, preprocesses them, and can run a compact inference model if the selected model and feature pipeline fit its compute and memory limits. A PC dashboard can display motor parameters, anomaly flags and logged history.

## 4. Development stages

### Stage 1 — Hardware data acquisition

1. Build a low-voltage test bench using a 12 V BLDC motor and a compatible driver.
2. Mount the vibration sensor rigidly to the motor housing.
3. Mount the temperature sensor consistently on the motor casing.
4. Measure current using a sensor rated for the motor and driver.
5. Stream timestamped readings to a PC and verify sensor calibration, sampling rate and noise.

### Stage 2 — Edge inference

1. Collect real readings at multiple speeds and loads.
2. Label normal operating conditions and controlled test conditions.
3. Train and validate the anomaly model on a PC using representative data.
4. Export a compact model or implement a suitable lightweight inference method for the ESP32.
5. Verify that preprocessing, feature order, scaling and inference match the training pipeline.
6. Measure inference latency, RAM and flash usage on the target.

### Stage 3 — Validation

- Compare anomaly detections against labelled test runs.
- Test across speed, load and temperature ranges.
- Track false positives and missed detections.
- Do not treat an anomaly flag as a confirmed fault diagnosis.
- Do not claim predictive-maintenance performance until validated using sufficient real, labelled data.

## 5. Important engineering and safety considerations

- Start with an isolated, low-voltage DC test setup.
- Use a power supply and motor driver rated for the motor's operating and stall current.
- Add appropriate fusing, current limiting, emergency disconnect and mechanical guarding.
- Keep sensor wiring away from high-current switching paths where practical; use suitable grounding, filtering and cable routing.
- Do not connect ESP32 GPIO or low-voltage sensor circuits directly to mains or motor phase wiring.
- Any measurement on mains-powered or high-voltage motor-drive equipment requires appropriately rated isolated instrumentation, protection and qualified engineering practices.
- Validate sensor ranges, sampling rates, mounting and calibration before interpreting the data.

## 6. Current project status and limitations

The repository's existing Python prototype uses synthetic data and an Isolation Forest model. It currently performs inference on a computer. The hardware architecture in this guide is a proposed extension; it has not yet been built or validated. The listed components are starting points, not a complete industrial instrumentation design.

## 7. Future improvements

- Add a higher-bandwidth accelerometer and vibration features such as FFT bands, RMS, peak and crest factor.
- Add RPM/speed measurement and load context.
- Evaluate temperature and current sensor calibration.
- Compare Isolation Forest with simpler threshold and one-class approaches.
- Add a dashboard, timestamped logging and model/version tracking.
- Evaluate deployment on ESP32-S3 or STM32 after measuring model resource requirements.
