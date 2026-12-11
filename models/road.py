class Road:
    """A one-way road segment connecting a start and an end intersection."""

    VALID_TYPES = {"urban", "motorway"}

    def __init__(self, code, name, length, speed_limit, road_type,
                 start_intersection, end_intersection, min_speed=0,
                 closed_to_heavy=False):
        if length <= 0:
            raise ValueError("Road length must be positive.")
        if speed_limit <= 0:
            raise ValueError("Speed limit must be positive.")
        if road_type not in self.VALID_TYPES:
            raise ValueError(f"road_type must be one of {self.VALID_TYPES}")

        self.code = code
        self.name = name
        self.length = float(length)
        self.speed_limit = float(speed_limit)
        self.road_type = road_type
        self.start_intersection = start_intersection
        self.end_intersection = end_intersection
        self.min_speed = float(min_speed)
        self.closed_to_heavy = bool(closed_to_heavy)

    def is_prohibited_for(self, vehicle):
        """Return True when this road is forbidden to the given vehicle."""
        if self.road_type == "urban" and self.closed_to_heavy and vehicle.vehicle_type == "heavy":
            return True
        if self.road_type == "motorway":
            legal_speed = vehicle.calculate_legal_speed(self)
            return vehicle.max_speed < self.min_speed or legal_speed < self.min_speed
        return False

    def __repr__(self):
        return f"Road({self.code!r}, {self.name!r})"
