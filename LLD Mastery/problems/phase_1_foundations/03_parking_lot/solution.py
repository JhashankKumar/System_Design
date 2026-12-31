from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
import threading
from uuid import uuid4


class SpotSize(IntEnum):
    MOTORCYCLE = 1
    COMPACT = 2
    LARGE = 3


class VehicleType(IntEnum):
    MOTORCYCLE = 1
    CAR = 2
    BUS = 3

    @property
    def required_spots(self) -> int:
        return 5 if self is VehicleType.BUS else 1

    @property
    def minimum_spot_size(self) -> SpotSize:
        return {
            VehicleType.MOTORCYCLE: SpotSize.MOTORCYCLE,
            VehicleType.CAR: SpotSize.COMPACT,
            VehicleType.BUS: SpotSize.LARGE,
        }[self]


@dataclass(frozen=True)
class Vehicle:
    vehicle_id: str
    vehicle_type: VehicleType

    def __post_init__(self) -> None:
        if not isinstance(self.vehicle_id, str) or not self.vehicle_id.strip():
            raise ValueError("Vehicle ID must be a non-empty string.")
        if not isinstance(self.vehicle_type, VehicleType):
            raise ValueError("vehicle_type must be a VehicleType.")


@dataclass
class ParkingSpot:
    size: SpotSize
    occupied_by: str | None = None


@dataclass(frozen=True)
class ParkingTicket:
    ticket_id: str
    vehicle_id: str
    level: int
    row: int
    start_spot: int
    spot_count: int


class ParkingLot:
    """Allocate and release physical spaces in an ordered multi-level lot."""

    def __init__(self, layouts: list[list[list[SpotSize]]]) -> None:
        if not isinstance(layouts, list) or not layouts:
            raise ValueError("A parking lot must contain at least one level.")

        self._levels: list[list[list[ParkingSpot]]] = []
        for level_layout in layouts:
            if not isinstance(level_layout, list):
                raise ValueError("Each level must contain a list of rows.")
            rows: list[list[ParkingSpot]] = []
            for row_layout in level_layout:
                if not isinstance(row_layout, list):
                    raise ValueError("Each row must contain a list of spot sizes.")
                if any(not isinstance(size, SpotSize) for size in row_layout):
                    raise ValueError("Every spot size must be a SpotSize.")
                rows.append([ParkingSpot(size) for size in row_layout])
            self._levels.append(rows)

        self._active_tickets: dict[str, ParkingTicket] = {}
        self._active_vehicles: dict[str, Vehicle] = {}
        self._lock = threading.Lock()

    def park(self, vehicle: Vehicle) -> ParkingTicket:
        if not isinstance(vehicle, Vehicle):
            raise ValueError("park expects a Vehicle.")

        # Decision 4: Search and mark every requested spot in one critical section.
        with self._lock:
            if any(
                active.vehicle_id == vehicle.vehicle_id
                for active in self._active_tickets.values()
            ):
                raise ValueError(f"Vehicle {vehicle.vehicle_id!r} is already parked.")

            count = vehicle.vehicle_type.required_spots
            minimum_size = vehicle.vehicle_type.minimum_spot_size
            for level_index, rows in enumerate(self._levels):
                for row_index, spots in enumerate(rows):
                    for start in range(len(spots) - count + 1):
                        run = spots[start : start + count]
                        if all(
                            spot.occupied_by is None and spot.size >= minimum_size
                            for spot in run
                        ):
                            ticket = ParkingTicket(
                                ticket_id=str(uuid4()),
                                vehicle_id=vehicle.vehicle_id,
                                level=level_index,
                                row=row_index,
                                start_spot=start,
                                spot_count=count,
                            )
                            for spot in run:
                                spot.occupied_by = ticket.ticket_id
                            self._active_tickets[ticket.ticket_id] = ticket
                            self._active_vehicles[ticket.ticket_id] = vehicle
                            return ticket

        raise ValueError(f"No suitable parking space is available for {vehicle.vehicle_type.name}.")

    def unpark(self, ticket: ParkingTicket) -> Vehicle:
        if not isinstance(ticket, ParkingTicket):
            raise ValueError("unpark expects a ParkingTicket.")

        # Decision 3: Only the exact active ticket can release its recorded run.
        with self._lock:
            active_ticket = self._active_tickets.get(ticket.ticket_id)
            if active_ticket != ticket:
                raise ValueError("Ticket is unknown, altered, or already used.")

            row = self._levels[ticket.level][ticket.row]
            spots = row[ticket.start_spot : ticket.start_spot + ticket.spot_count]
            if len(spots) != ticket.spot_count or any(
                spot.occupied_by != ticket.ticket_id for spot in spots
            ):
                raise RuntimeError("Parking occupancy is inconsistent with its ticket.")

            for spot in spots:
                spot.occupied_by = None
            del self._active_tickets[ticket.ticket_id]
            return self._active_vehicles.pop(ticket.ticket_id)


if __name__ == "__main__":
    lot = ParkingLot(
        [
            [
                [SpotSize.MOTORCYCLE, SpotSize.COMPACT, SpotSize.LARGE, SpotSize.LARGE],
                [SpotSize.LARGE, SpotSize.LARGE, SpotSize.LARGE, SpotSize.LARGE, SpotSize.LARGE],
            ]
        ]
    )
    car_ticket = lot.park(Vehicle("car-17", VehicleType.CAR))
    bus_ticket = lot.park(Vehicle("bus-4", VehicleType.BUS))
    print(f"Car parked at row {car_ticket.row}, spot {car_ticket.start_spot}.")
    print(f"Bus occupies {bus_ticket.spot_count} consecutive spots.")
    print(f"Departing vehicle: {lot.unpark(car_ticket).vehicle_id}")
