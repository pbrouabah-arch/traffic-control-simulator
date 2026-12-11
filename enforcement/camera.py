class RedLightCamera:
    def __init__(self, code, road_code, traffic_light):
        self.code = code
        self.road_code = road_code
        self.traffic_light = traffic_light

    def detect_red_light(self, vehicle):
        # Cameras report every vehicle that crosses on red, including emergencies.
        return self.traffic_light.state_for(self.road_code) != "green"
