import numpy as np

FEATURES = ["current_a", "case_temperature_c", "vibration_rms_g"]


def generate_normal_motor_data(n=1500, seed=42):
    """Generate synthetic normal BLDC readings across varying load."""
    rng = np.random.default_rng(seed)
    load = rng.uniform(0.25, 0.85, n)
    current = 0.65 + 3.0 * load + rng.normal(0, 0.12, n)
    temperature = 29 + 12 * load + rng.normal(0, 1.8, n)
    vibration = 0.12 + 0.16 * load + rng.normal(0, 0.025, n)
    return np.column_stack([current, temperature, np.clip(vibration, 0.02, None)])


def demo_motor_cases():
    return [
        ("Normal - light load", [1.55, 34.0, 0.16]),
        ("Normal - higher load", [3.05, 41.0, 0.25]),
        ("Possible imbalance", [2.10, 38.0, 0.78]),
        ("High current / overload", [5.80, 47.0, 0.31]),
        ("High temperature", [2.70, 76.0, 0.24]),
        ("Unusual combined reading", [5.30, 72.0, 0.92]),
    ]
