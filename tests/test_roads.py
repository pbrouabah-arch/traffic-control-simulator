import unittest
from models.road import Road
from models.vehicle import PrivateVehicle, HeavyVehicle


class RoadTests(unittest.TestCase):
    def test_heavy_vehicle_forbidden_on_closed_urban_road(self):
        road = Road("R1", "Street", 100, 50, "urban", "I1", "I2", closed_to_heavy=True)
        truck = HeavyVehicle("TR-1", 100, 40, ["R1"])
        self.assertTrue(road.is_prohibited_for(truck))

    def test_private_vehicle_allowed_on_normal_urban_road(self):
        road = Road("R1", "Street", 100, 50, "urban", "I1", "I2")
        car = PrivateVehicle("CAR-1", 120, 40, ["R1"])
        self.assertFalse(road.is_prohibited_for(car))


if __name__ == "__main__":
    unittest.main()
