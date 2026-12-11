class Intersection:
    """A junction and the rule used to authorize vehicles to cross."""

    VALID_TYPES = {"traffic_light", "priority", "traffic_officer"}

    def __init__(self, code, name, intersection_type, road_codes, traffic_light=None):
        if intersection_type not in self.VALID_TYPES:
            raise ValueError(f"intersection_type must be one of {self.VALID_TYPES}")
        self.code = code
        self.name = name
        self.intersection_type = intersection_type
        self.road_codes = list(road_codes)
        self.traffic_light = traffic_light

    def can_cross(self, incoming_road, vehicle, queues=None, traffic_officer_allows=True):
        if self.intersection_type == "traffic_light":
            if self.traffic_light is None:
                return False
            return self.traffic_light.can_cross(incoming_road)
        if self.intersection_type == "priority":
            # The main road is the first road listed.
            main_road = self.road_codes[0]
            if incoming_road == main_road:
                return True
            if queues is None:
                return True
            return not queues.get(main_road, [])
        if self.intersection_type == "traffic_officer":
            return traffic_officer_allows
        return False
