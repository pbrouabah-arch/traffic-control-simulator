from models import District, Road, Intersection, TrafficLight, Scenario, PrivateVehicle, HeavyVehicle, EmergencyVehicle
from enforcement import EnforcementOfficer, TrafficOfficer, Radar, RedLightCamera
from records import OffenceRegister
from simulation import Simulator


def build_demo():
    district = District("Central District")

    district.add_road(Road("R1", "Main Street", 300, 50, "urban", "I1", "I2"))
    district.add_road(Road("R2", "Market Road", 250, 40, "urban", "I2", "I3"))
    district.add_road(Road("R3", "Ring Road", 500, 70, "motorway", "I3", "I4", min_speed=60))

    light = TrafficLight("TL1", "R1", "R2")
    district.add_intersection(Intersection("I2", "Central Junction", "traffic_light", ["R1", "R2"], light))

    scenario = Scenario("Morning traffic")
    scenario.add_vehicle(PrivateVehicle("AA-101", 120, 72, ["R1", "R2"]))
    scenario.add_vehicle(HeavyVehicle("BB-202", 100, 38, ["R1", "R2"]))
    scenario.add_vehicle(EmergencyVehicle("CC-303", 160, 65, ["R1", "R2"]))

    district.add_enforcement_unit(EnforcementOfficer("E1", "Officer One", "R1", position=150))
    district.add_enforcement_unit(Radar("RD1", "R1", position=200, tolerance=5))
    district.add_enforcement_unit(RedLightCamera("CAM1", "R1", light))

    return district, scenario


def main():
    district, scenario = build_demo()
    register = OffenceRegister()
    simulator = Simulator(district, scenario, register)

    print(f"Starting simulation: {scenario.name}")
    simulator.run(max_seconds=300)
    simulator.display_results()


if __name__ == "__main__":
    main()
