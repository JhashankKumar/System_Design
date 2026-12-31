from __future__ import annotations

from enum import IntEnum
import threading


class VehicleType(IntEnum):
    BIG = 1
    MEDIUM = 2
    SMALL = 3


class ParkingSystem:
    """Reserve fixed-capacity parking spaces by vehicle class."""

    def __init__(self, big: int, medium: int, small: int) -> None:
        capacities = {
            VehicleType.BIG: big,
            VehicleType.MEDIUM: medium,
            VehicleType.SMALL: small,
        }
        for vehicle_type, capacity in capacities.items():
            if type(capacity) is not int or capacity < 0:
                raise ValueError(
                    f"Capacity for {vehicle_type.name.lower()} must be a "
                    "non-negative integer."
                )

        # Decision 2: Counts are enough; individual spot identities are out of scope.
        self._available_spots = capacities
        self._lock = threading.Lock()

    def add_car(self, car_type: int | VehicleType) -> bool:
        if isinstance(car_type, bool):
            raise ValueError("Vehicle type must be 1 (big), 2 (medium), or 3 (small).")
        if not isinstance(car_type, int):
            raise ValueError("Vehicle type must be 1 (big), 2 (medium), or 3 (small).")
        try:
            vehicle_type = VehicleType(car_type)
        except (TypeError, ValueError) as error:
            raise ValueError(
                "Vehicle type must be 1 (big), 2 (medium), or 3 (small)."
            ) from error

        # Decision 3: Keep the capacity check and reservation atomic.
        with self._lock:
            if self._available_spots[vehicle_type] == 0:
                return False
            self._available_spots[vehicle_type] -= 1
            return True


if __name__ == "__main__":
    print("--- Parking System Walkthrough ---")
    parking = ParkingSystem(big=1, medium=1, small=0)
    for label, vehicle_type in (
        ("big", VehicleType.BIG),
        ("second big", VehicleType.BIG),
        ("medium", VehicleType.MEDIUM),
        ("small", VehicleType.SMALL),
    ):
        print(f"{label.capitalize()} car admitted: {parking.add_car(vehicle_type)}")
