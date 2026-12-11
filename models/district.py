class District:
    """Contains the fixed road network and enforcement placements."""

    def __init__(self, name):
        self.name = name
        self.roads = {}
        self.intersections = {}
        self.enforcement_units = []

    def add_road(self, road):
        if road.code in self.roads:
            raise ValueError(f"Road {road.code} already exists.")
        self.roads[road.code] = road

    def add_intersection(self, intersection):
        if intersection.code in self.intersections:
            raise ValueError(f"Intersection {intersection.code} already exists.")
        self.intersections[intersection.code] = intersection

    def add_enforcement_unit(self, unit):
        road_code = getattr(unit, "road_code", None)
        if road_code not in self.roads:
            raise ValueError(f"Unknown road for enforcement unit: {road_code}")
        self.enforcement_units.append(unit)

    def close_road_to_heavy_vehicles(self, road_code):
        self.roads[road_code].closed_to_heavy = True

    def get_road(self, road_code):
        return self.roads[road_code]
