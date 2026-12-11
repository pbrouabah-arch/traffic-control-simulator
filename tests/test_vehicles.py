import unittest
from models.road import Road
from models.vehicle import PrivateVehicle, HeavyVehicle, EmergencyVehicle


class VehicleTests(unittest.TestCase):
    def setUp(self):
        self.road = Road("R1", "Main Street", 100, 70, "urban", "I1", "I2")

    def test_vehicle_legal_speed_uses_family_factor(self):
        car = PrivateVehicle("CAR-1", 120, 60, ["R1"])
        truck = HeavyVehicle("TR-1", 100, 50, ["R1"])
        ambulance = EmergencyVehicle("AMB-1", 160, 80, ["R1"])
        self.assertEqual(car.calculate_legal_speed(self.road), 70)
        self.assertEqual(truck.calculate_legal_speed(self.road), 56)
        self.assertEqual(ambulance.calculate_legal_speed(self.road), 91)

    def test_vehicle_moves_one_second(self):
        car = PrivateVehicle("CAR-1", 120, 72, ["R1"])
        car.move(self.road)
        self.assertAlmostEqual(car.position, 20)


if __name__ == "__main__":
    unittest.main()
