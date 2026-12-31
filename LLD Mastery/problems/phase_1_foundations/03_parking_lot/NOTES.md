# Problem 03: Design a Parking Lot

## 1. The Core Problem in Plain English

A parking lot must assign physical spaces to arriving vehicles and later release
the exact spaces they occupied. Think of it as a hotel room key: the attendant
must find a room that fits the guest, remember the reservation, and ensure the
same room is not promised twice. A few independent counters (as in Problem 02)
cannot represent location, multi-space vehicles, or departures.

## 2. Clarifying Questions & Locked Constraints

1. The lot is an in-memory collection of levels, rows, and ordered spots; there
   are no gates, payments, reservations, or persistence.
2. Spots are `MOTORCYCLE`, `COMPACT`, or `LARGE`. Motorcycles fit any spot,
   cars fit compact or large spots, and buses require five consecutive large
   spots in the same row.
3. Each vehicle is represented by a unique non-empty ID and one of the three
   vehicle sizes. A vehicle uses one spot, except a bus, which uses five.
4. Parking chooses the first eligible contiguous run in level/row/spot order.
   The caller receives a ticket identifying the occupied run; unpark releases
   only that exact active ticket.
5. A single process may have concurrent arrivals and departures. A lot-wide
   lock makes each complete search-and-reserve or validate-and-release atomic.
   Unknown or stale tickets are errors, not silent success.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Model layout explicitly as levels, rows, and spots

- **Decision**: Store each level as ordered rows of `ParkingSpot` objects.
- **Alternatives Considered**: Keep only counts by spot size; model every
  coordinate using a general-purpose graph.
- **Why Rejected**: Counts cannot enforce adjacency for buses. A graph is
  unnecessary because the only spatial rule is a contiguous run in one row.

### Decision 2: Encode fit rules and size in enums

- **Decision**: Give `VehicleType` a required spot count and minimum spot size;
  scan for the first run satisfying those values.
- **Alternatives Considered**: Put size checks in separate vehicle subclasses;
  duplicate `if/elif` logic throughout the search.
- **Why Rejected**: The fixed three-size policy is small enough for declarative
  enum data. Subclasses add indirection without a behavior that varies per
  instance, while repeated branches can disagree.

### Decision 3: Return an immutable ticket and track it centrally

- **Decision**: `ParkingTicket` records its ID, vehicle ID, level, row, start,
  and length. The lot maps active ticket IDs to tickets and marks spots with
  their ticket ID.
- **Alternatives Considered**: Let callers specify the spots to free; keep only
  an occupied flag and infer departure state from spot contents.
- **Why Rejected**: Caller-selected release can free another vehicle's space.
  Ticket identity makes ownership and duplicate departures checkable.

### Decision 4: Use one short lot-wide critical section

- **Decision**: Protect the full search/update and ticket validation/update
  with one `threading.Lock`.
- **Alternatives Considered**: No synchronization; independent locks per spot
  or level.
- **Why Rejected**: A search that reserves spots incrementally needs lock
  ordering and rollback with fine-grained locks. One lock keeps the transaction
  easy to reason about and is suitable for this small teaching model.

## 4. Design Patterns Used

- **Encapsulation** keeps occupancy and active-ticket state inside the lot.
- **Value objects** (`Vehicle`, `ParkingTicket`) make domain inputs and the
  returned allocation explicit.
- **Strategy-like policy data** on `VehicleType` selects the required spot
  count and minimum size without a separate hierarchy for three fixed rules.
- **Critical section** makes allocation and release indivisible to concurrent
  callers. No Factory or Observer is needed for the locked scope.

## 5. Class & Interaction Blueprint

```text
Caller --park(Vehicle)--> ParkingLot --searches--> Level / Row / ParkingSpot
  ^                           |                         |
  |                           +-- creates ticket ------> occupancy=ticket_id
  +<-------------------------- ParkingTicket            |
  |                                                     |
  +--unpark(ticket)----------> validate active ticket -> clear exact run

VehicleType: MOTORCYCLE(1, MOTORCYCLE) | CAR(1, COMPACT) | BUS(5, LARGE)
ParkingSpot: size, occupied_by
ParkingTicket: id, vehicle_id, level, row, start, spot_count
```

## Interview Follow-Up Curveballs

1. **What if drivers can reserve a space before arriving?** Add a reservation
   state and expiry policy to spots, and make arrival convert a reservation to
   an active ticket under the same atomic operation. The reservation identity
   must be checked so an expired hold cannot occupy a spot forever.
2. **What if the lot should choose the closest available space?** Add distance
   metadata to spots and replace the deterministic scan with a policy that
   orders candidates by distance. Keep the candidate selection and reservation
   in the same critical section (or use an indexed transactional allocator).
3. **What if payment or gates run in separate services?** Keep the lot's
   allocation API independent and introduce an application service that
   coordinates payment/gate events. A production design would persist tickets
   and use idempotent operations or an outbox; this in-memory lock cannot
   provide cross-process consistency.
