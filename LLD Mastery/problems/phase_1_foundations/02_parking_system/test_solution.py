import threading
import unittest

from solution import ParkingSystem, VehicleType


class TestParkingSystem(unittest.TestCase):
    def test_each_vehicle_type_uses_its_own_capacity(self) -> None:
        parking = ParkingSystem(big=1, medium=2, small=0)

        self.assertTrue(parking.add_car(1))
        self.assertFalse(parking.add_car(VehicleType.BIG))
        self.assertTrue(parking.add_car(2))
        self.assertTrue(parking.add_car(2))
        self.assertFalse(parking.add_car(2))
        self.assertFalse(parking.add_car(3))

    def test_invalid_vehicle_type_is_rejected(self) -> None:
        parking = ParkingSystem(big=1, medium=1, small=1)

        for invalid_type in (0, 4, -1, 1.0, "big", None, True):
            with self.subTest(invalid_type=invalid_type):
                with self.assertRaises(ValueError):
                    parking.add_car(invalid_type)

        self.assertTrue(parking.add_car(1))

    def test_capacities_must_be_non_negative_integers(self) -> None:
        for capacities in ((-1, 0, 0), (1, 1.5, 1), (0, True, 0)):
            with self.subTest(capacities=capacities):
                with self.assertRaises(ValueError):
                    ParkingSystem(*capacities)

        zero_capacity = ParkingSystem(0, 0, 0)
        self.assertFalse(zero_capacity.add_car(1))

    def test_concurrent_arrivals_do_not_overbook(self) -> None:
        parking = ParkingSystem(big=1, medium=0, small=0)
        thread_count = 20
        barrier = threading.Barrier(thread_count)
        results: list[bool] = []
        results_lock = threading.Lock()

        def arrive() -> None:
            barrier.wait()
            result = parking.add_car(VehicleType.BIG)
            with results_lock:
                results.append(result)

        threads = [threading.Thread(target=arrive) for _ in range(thread_count)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        self.assertEqual(results.count(True), 1)
        self.assertEqual(results.count(False), thread_count - 1)


if __name__ == "__main__":
    unittest.main()
