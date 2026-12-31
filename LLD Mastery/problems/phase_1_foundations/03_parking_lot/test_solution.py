import threading
import unittest

from solution import ParkingLot, ParkingTicket, SpotSize, Vehicle, VehicleType


class TestParkingLot(unittest.TestCase):
    def test_vehicle_fit_preferences_and_ticket_release(self) -> None:
        lot = ParkingLot(
            [[[SpotSize.MOTORCYCLE, SpotSize.COMPACT, SpotSize.LARGE]]]
        )
        motorcycle = Vehicle("m-1", VehicleType.MOTORCYCLE)
        car = Vehicle("c-1", VehicleType.CAR)
        self.assertEqual(lot.unpark(lot.park(motorcycle)), motorcycle)
        ticket = lot.park(car)
        self.assertEqual(ticket.start_spot, 1)
        self.assertEqual(lot.unpark(ticket), car)

    def test_bus_requires_five_consecutive_large_spots_in_same_row(self) -> None:
        separated_large_spots = [
            SpotSize.LARGE,
            SpotSize.COMPACT,
            SpotSize.LARGE,
            SpotSize.LARGE,
            SpotSize.LARGE,
            SpotSize.LARGE,
            SpotSize.LARGE,
        ]
        lot = ParkingLot([[separated_large_spots]])
        ticket = lot.park(Vehicle("bus", VehicleType.BUS))
        self.assertEqual((ticket.row, ticket.start_spot, ticket.spot_count), (0, 2, 5))

        no_cross_row_run = ParkingLot(
            [
                [[SpotSize.LARGE] * 3, [SpotSize.LARGE] * 2],
            ]
        )
        with self.assertRaises(ValueError):
            no_cross_row_run.park(Vehicle("bus-2", VehicleType.BUS))

    def test_no_space_duplicate_vehicle_and_stale_or_altered_ticket(self) -> None:
        lot = ParkingLot([[[SpotSize.COMPACT]]])
        vehicle = Vehicle("car", VehicleType.CAR)
        ticket = lot.park(vehicle)
        with self.assertRaises(ValueError):
            lot.park(vehicle)
        with self.assertRaises(ValueError):
            lot.park(Vehicle("car-2", VehicleType.CAR))

        altered = ParkingTicket(
            ticket.ticket_id,
            ticket.vehicle_id,
            ticket.level,
            ticket.row,
            ticket.start_spot + 1,
            ticket.spot_count,
        )
        with self.assertRaises(ValueError):
            lot.unpark(altered)
        self.assertEqual(lot.unpark(ticket), vehicle)
        with self.assertRaises(ValueError):
            lot.unpark(ticket)

    def test_layout_and_vehicle_validation(self) -> None:
        for invalid_layout in ([], [[["large"]]], [[["large", 2]]]):
            with self.subTest(layout=invalid_layout):
                with self.assertRaises(ValueError):
                    ParkingLot(invalid_layout)
        for vehicle_id, vehicle_type in (("", VehicleType.CAR), ("v", 1)):
            with self.subTest(vehicle_id=vehicle_id, vehicle_type=vehicle_type):
                with self.assertRaises(ValueError):
                    Vehicle(vehicle_id, vehicle_type)

    def test_concurrent_arrivals_do_not_overbook(self) -> None:
        lot = ParkingLot([[[SpotSize.COMPACT]]])
        barrier = threading.Barrier(12)
        results: list[bool] = []
        results_lock = threading.Lock()

        def park(index: int) -> None:
            barrier.wait()
            try:
                lot.park(Vehicle(f"car-{index}", VehicleType.CAR))
                result = True
            except ValueError:
                result = False
            with results_lock:
                results.append(result)

        threads = [threading.Thread(target=park, args=(i,)) for i in range(12)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(results.count(True), 1)
        self.assertEqual(results.count(False), 11)


if __name__ == "__main__":
    unittest.main()
