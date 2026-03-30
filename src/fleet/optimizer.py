from typing import List, Dict
import numpy as np

class FleetOptimizer:
    def optimize_charging_schedule(self, vehicles: List[Dict]):
        # Optimize fleet charging to minimize grid load
        schedules = []
        for v in vehicles:
            priority = 1 - v['battery_soc']
            schedules.append({
                "vehicle_id": v['id'],
                "start_time": self._calculate_start(priority),
                "duration": (100 - v['battery_soc']) * 0.5
            })
        return schedules

    def _calculate_start(self, priority):
        return int(priority * 8)  # Hours from now
