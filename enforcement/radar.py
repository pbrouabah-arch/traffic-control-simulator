class Radar:
    def __init__(self, code, road_code, position, tolerance=0):
        self.code = code
        self.road_code = road_code
        self.position = float(position)
        self.tolerance = float(tolerance)

    def detect_speeding(self, vehicle, road):
        if vehicle.vehicle_type == "emergency":
            return False
        legal_speed = vehicle.calculate_legal_speed(road)
        return vehicle.actual_speed > legal_speed + self.tolerance
