import numpy as np
from sklearn.ensemble import IsolationForest

class BatteryHealthEstimator:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1)

    def estimate_soh(self, voltage, current, temp, cycles):
        # State of Health estimation
        capacity_fade = 1 - (cycles * 0.0001)
        temp_factor = 1 - abs(temp - 25) * 0.001
        return max(0, min(1, capacity_fade * temp_factor))

    def predict_degradation(self, history):
        # Predict future battery degradation
        if len(history) < 10:
            return None
        trend = np.polyfit(range(len(history)), history, 1)
        return trend[0]
