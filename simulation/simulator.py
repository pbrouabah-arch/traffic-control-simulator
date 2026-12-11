class Simulator:
    """Runs a simple discrete-time simulation (one update per second)."""

    def __init__(self, district, scenario, offence_register):
        self.district = district
        self.scenario = scenario
        self.register = offence_register
        self.time = 0
        self.active_vehicles = []
        self.departure_index = 0
        self.queues = {code: [] for code in district.roads}

    def run(self, max_seconds=3600):
        self.scenario.validate_itineraries(self.district)

        while (self.departure_index < len(self.scenario.vehicles)
               or self.active_vehicles) and self.time < max_seconds:
            self.step()
        if self.time >= max_seconds and (self.departure_index < len(self.scenario.vehicles)
                                         or self.active_vehicles):
            print("Simulation stopped: maximum time reached.")
        return self.time

    def step(self):
        self.time += 1

        # Traffic lights update once per simulated second.
        for intersection in self.district.intersections.values():
            if intersection.traffic_light:
                intersection.traffic_light.tick()

        # One vehicle leaves the scenario queue per second.
        if self.departure_index < len(self.scenario.vehicles):
            vehicle = self.scenario.vehicles[self.departure_index]
            self.departure_index += 1
            self.active_vehicles.append(vehicle)
            self._check_prohibited_road(vehicle)

        # Move vehicles that have not reached the end of their current road.
        for vehicle in list(self.active_vehicles):
            if vehicle.finished or vehicle.waiting:
                continue
            road = self.district.get_road(vehicle.current_road_code)
            vehicle.move(road)
            self._check_speeding(vehicle, road)

        # Process vehicles waiting at the end of each road, in arrival order.
        for road_code, queue in self.queues.items():
            road = self.district.get_road(road_code)
            for vehicle in self.active_vehicles:
                if vehicle.current_road_code == road_code and vehicle.waiting and vehicle not in queue:
                    queue.append(vehicle)
            if not queue:
                continue
            vehicle = queue[0]
            if self._can_leave_road(vehicle, road):
                queue.pop(0)
                self._check_red_light(vehicle, road)
                vehicle.advance_to_next_road()
                if vehicle.finished:
                    self.active_vehicles.remove(vehicle)
                else:
                    self._check_prohibited_road(vehicle)

    def _can_leave_road(self, vehicle, road):
        next_index = vehicle.itinerary_index + 1
        if next_index >= len(vehicle.itinerary):
            return True
        intersection = next(
            (item for item in self.district.intersections.values()
             if item.code == road.end_intersection), None
        )
        if intersection is None:
            return True
        next_road = vehicle.itinerary[next_index]
        if next_road not in intersection.road_codes:
            return False
        return intersection.can_cross(road.code, vehicle, self.queues)

    def _check_prohibited_road(self, vehicle):
        road = self.district.get_road(vehicle.current_road_code)
        if road.is_prohibited_for(vehicle):
            if vehicle.commit_offence(road.code, "prohibited_road"):
                self.register.record_committed(vehicle, road, self.time, "prohibited_road")
            for unit in self.district.enforcement_units:
                if getattr(unit, "road_code", None) == road.code and hasattr(unit, "detect_offence"):
                    if unit.detect_offence(vehicle, road, "prohibited_road"):
                        self.register.report(vehicle, road, self.time, "prohibited_road",
                                             getattr(unit, "name", getattr(unit, "code", getattr(unit, "badge_number", "unknown"))))

    def _check_speeding(self, vehicle, road):
        if vehicle.vehicle_type == "emergency":
            return
        if vehicle.actual_speed > vehicle.calculate_legal_speed(road):
            if vehicle.commit_offence(road.code, "speeding"):
                self.register.record_committed(vehicle, road, self.time, "speeding")

        for unit in self.district.enforcement_units:
            if getattr(unit, "road_code", None) != road.code:
                continue
            detected = False
            if hasattr(unit, "detect_speeding"):
                detected = unit.detect_speeding(vehicle, road)
            elif hasattr(unit, "detect_offence"):
                detected = unit.detect_offence(vehicle, road, "speeding")
            if detected:
                self.register.report(vehicle, road, self.time, "speeding",
                                     getattr(unit, "name", getattr(unit, "code", getattr(unit, "badge_number", "unknown"))))

    def _check_red_light(self, vehicle, road):
        intersection = next(
            (item for item in self.district.intersections.values()
             if item.code == road.end_intersection), None
        )
        if not intersection or not intersection.traffic_light:
            return
        if intersection.traffic_light.state_for(road.code) == "green":
            return
        if vehicle.runs_red_lights or vehicle.vehicle_type == "emergency":
            if vehicle.commit_offence(road.code, "red_light"):
                self.register.record_committed(vehicle, road, self.time, "red_light")
            for unit in self.district.enforcement_units:
                if getattr(unit, "road_code", None) == road.code and hasattr(unit, "detect_red_light"):
                    if unit.detect_red_light(vehicle):
                        self.register.report(vehicle, road, self.time, "red_light",
                                             getattr(unit, "name", getattr(unit, "code", "camera")))

    def display_results(self):
        print("\\n========== SIMULATION RESULTS ==========")
        print(f"District: {self.district.name}")
        print(f"Simulation duration: {self.time} seconds")
        print(f"Committed offences: {len(self.register.committed)}")
        print(f"Reported offences: {len(self.register.reported)}")
        print(f"Detection rate: {self.register.detection_rate():.2f}%")

        print("\\nReported offences:")
        if not self.register.reported:
            print("  None")
        for offence in self.register.reported:
            print(f"  {offence.registration}: {offence.offence_type} on "
                  f"{offence.road_code} at t={offence.time}s "
                  f"(reported by {offence.reported_by})")

        print("\\nCommitted but undetected offences:")
        if not self.register.undetected:
            print("  None")
        for offence in self.register.undetected:
            print(f"  {offence.registration}: {offence.offence_type} on {offence.road_code}")
