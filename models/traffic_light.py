class TrafficLight:
    """Two alternating lights: one green while the other is red."""

    GREEN_SECONDS = 30
    ORANGE_SECONDS = 5
    RED_SECONDS = 30

    def __init__(self, code, first_road, second_road):
        self.code = code
        self.roads = [first_road, second_road]
        self.green_road_index = 0
        self.state = "green"
        self.elapsed = 0

    def state_for(self, road_code):
        index = self.roads.index(road_code)
        if index != self.green_road_index:
            return "red"
        return self.state

    def can_cross(self, road_code):
        return self.state_for(road_code) == "green"

    def tick(self):
        self.elapsed += 1
        duration = {
            "green": self.GREEN_SECONDS,
            "orange": self.ORANGE_SECONDS,
            "red": self.RED_SECONDS,
        }[self.state]
        if self.elapsed >= duration:
            self.elapsed = 0
            if self.state == "green":
                self.state = "orange"
            elif self.state == "orange":
                self.state = "red"
            else:
                self.state = "green"
                self.green_road_index = 1 - self.green_road_index
