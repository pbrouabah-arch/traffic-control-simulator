class Scenario:
    """An ordered collection of vehicles to be released into the district."""

    def __init__(self, name):
        self.name = name
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def validate_itineraries(self, district):
        for vehicle in self.vehicles:
            for index, road_code in enumerate(vehicle.itinerary):
                if road_code not in district.roads:
                    raise ValueError(f"Unknown road {road_code} in {vehicle.registration}'s itinerary.")
                if index:
                    previous = district.roads[vehicle.itinerary[index - 1]]
                    current = district.roads[road_code]
                    if previous.end_intersection != current.start_intersection:
                        raise ValueError(
                            f"Invalid itinerary for {vehicle.registration}: "
                            f"{previous.code} does not connect to {current.code}."
                        )
        return True
