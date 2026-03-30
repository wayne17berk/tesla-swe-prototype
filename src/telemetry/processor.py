import can
import numpy as np
from dataclasses import dataclass

@dataclass
class CANMessage:
    arbitration_id: int
    data: bytes
    timestamp: float

class TelemetryProcessor:
    def __init__(self):
        self.buffer = []

    def parse_battery_data(self, msg: CANMessage):
        if msg.arbitration_id == 0x102:
            voltage = int.from_bytes(msg.data[0:2], 'big') * 0.01
            current = int.from_bytes(msg.data[2:4], 'big', signed=True) * 0.1
            temp = int.from_bytes(msg.data[4:5], 'big') - 40
            return {"voltage": voltage, "current": current, "temp": temp}
        return None
