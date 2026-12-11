class PoliceOfficer:
    def __init__(self, badge_number, name, road_code, position=0):
        self.badge_number = badge_number
        self.name = name
        self.road_code = road_code
        self.position = float(position)

    def detect_offence(self, vehicle, road, offence_type):
        raise NotImplementedError("Subclasses must implement detection behaviour.")


class EnforcementOfficer(PoliceOfficer):
    """Reports speeding and prohibited-road offences without stopping vehicles."""

    def detect_offence(self, vehicle, road, offence_type):
        if vehicle.vehicle_type == "emergency":
            return False
        if offence_type == "speeding":
            return vehicle.actual_speed > vehicle.calculate_legal_speed(road)
        if offence_type == "prohibited_road":
            return road.is_prohibited_for(vehicle)
        return False


class TrafficOfficer(PoliceOfficer):
    """Controls crossing at an intersection; detection is handled by the simulator."""

    def detect_offence(self, vehicle, road, offence_type):
        if vehicle.vehicle_type == "emergency":
            return False
        return offence_type in {"speeding", "prohibited_road"}
