class Vehicle:
    """Base class shared by all vehicle families."""

    speed_factor = 1.0
    vehicle_type = "private"

    def __init__(self, registration, max_speed, usual_speed, itinerary,
                 runs_red_lights=False):
        if max_speed <= 0 or usual_speed <= 0:
            raise ValueError("Vehicle speeds must be positive.")
        if usual_speed > max_speed:
            raise ValueError("Usual speed cannot exceed maximum speed.")
        if not itinerary:
            raise ValueError("A vehicle must have at least one road in its itinerary.")

        self.registration = registration
        self.max_speed = float(max_speed)
        self.usual_speed = float(usual_speed)
        self.itinerary = list(itinerary)
        self.runs_red_lights = bool(runs_red_lights)
        self.itinerary_index = 0
        self.position = 0.0
        self.actual_speed = self.usual_speed
        self.finished = False
        self.waiting = False
        self.committed_offences = set()

    @property
    def current_road_code(self):
        if self.finished or self.itinerary_index >= len(self.itinerary):
            return None
        return self.itinerary[self.itinerary_index]

    def calculate_legal_speed(self, road):
        return road.speed_limit * self.speed_factor

    def move(self, road):
        """Move for one second; speed is in km/h and position in metres."""
        self.actual_speed = min(self.usual_speed, self.max_speed)
        self.position += self.actual_speed * 1000 / 3600
        if self.position >= road.length:
            self.position = road.length
            self.waiting = True

    def advance_to_next_road(self):
        self.itinerary_index += 1
        self.position = 0.0
        self.waiting = False
        if self.itinerary_index >= len(self.itinerary):
            self.finished = True

    def commit_offence(self, road_code, offence_type):
        key = (road_code, offence_type)
        if key in self.committed_offences:
            return False
        self.committed_offences.add(key)
        return True

    def __repr__(self):
        return f"{self.__class__.__name__}({self.registration!r})"


class PrivateVehicle(Vehicle):
    speed_factor = 1.0
    vehicle_type = "private"


class HeavyVehicle(Vehicle):
    speed_factor = 0.8
    vehicle_type = "heavy"


class EmergencyVehicle(Vehicle):
    speed_factor = 1.3
    vehicle_type = "emergency"

