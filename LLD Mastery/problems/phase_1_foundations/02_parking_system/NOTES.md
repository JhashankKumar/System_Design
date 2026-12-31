# Problem 02: Design a Parking System (Goldman Sachs)

## 1. The Core Problem in Plain English

We need a small parking garage that accepts three vehicle sizes: big, medium, and
small. Each size has its own fixed number of spaces. When a car arrives, the
system should reserve one space of the matching size if one is available and
report whether it succeeded.

The naive version keeps three counters and decrements one when a car arrives.
That works in a single-threaded demo, but two attendants could both see the
last space and promise it to different cars. The counter update and availability
check need to be one indivisible operation.

## 2. Clarifying Questions & Locked Constraints

1. **Vehicle classes**: There are exactly three independent classes: big,
   medium, and small. A car can only use a space of its own class; there is no
   cross-size parking.
2. **Capacity**: The garage is initialized with a non-negative integer capacity
   for each class. A zero-capacity class is valid and always full.
3. **Arrival operation**: `add_car` reports `True` when a matching space is
   reserved and `False` when that class is full. It does not create tickets or
   model departures.
4. **Input contract**: The public API accepts the class values `1` (big), `2`
   (medium), and `3` (small). Invalid values raise `ValueError` rather than
   being mistaken for a full garage.
5. **Concurrency**: Multiple threads may call `add_car` in one process. The
   check-and-decrement operation must be protected by a lock.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Represent the three classes with an enum

- **Decision**: Use `VehicleType`, an `IntEnum` whose values match the simple
  interview API (`1`, `2`, and `3`).
- **Alternatives Considered**:
  1. Scatter integer literals through the implementation.
  2. Use free-form strings such as `"big"` and `"small"`.
- **Why Rejected**: Literal numbers are easy to mix up and strings allow typos
  to travel too far. The enum names each supported class while keeping the
  familiar integer input.

### Decision 2: Store remaining capacity by vehicle type

- **Decision**: Keep one private dictionary from `VehicleType` to available
  spaces, initialized from the constructor capacities.
- **Alternatives Considered**:
  1. Maintain three separate counters.
  2. Create a `ParkingSpot` object for each physical space.
- **Why Rejected**: Separate counters duplicate the same operation and can drift
  out of sync. Individual spot objects add allocation and tracking complexity
  when the requirements only ask for counts, not spot identities or locations.

### Decision 3: Make reservation atomic with a lock

- **Decision**: Guard the availability check and decrement with one
  `threading.Lock`.
- **Alternatives Considered**:
  1. Leave the counter unprotected and assume calls are sequential.
  2. Use a separate lock per vehicle type.
- **Why Rejected**: An unprotected check-then-decrement can overbook a class
  under concurrent arrivals. Separate locks provide little value for this
  tiny state and introduce extra synchronization bookkeeping. A single short
  critical section is straightforward and correct.

### Decision 4: Return a boolean for capacity, raise for invalid input

- **Decision**: Return `False` only when a valid vehicle class has no remaining
  capacity; reject invalid classes with `ValueError`.
- **Alternatives Considered**:
  1. Return `False` for both full and invalid classes.
  2. Return an optional ticket or a richer result object.
- **Why Rejected**: Treating bad input as ordinary capacity failure hides caller
  bugs. Tickets and richer outcomes imply lifecycle features (such as leaving)
  that are outside this problem's scope.

## 4. Design Patterns Used

- **Encapsulation**: `ParkingSystem` owns its capacity state, so callers cannot
  reserve space by modifying a counter directly.
- **Enum-based value modeling**: `VehicleType` replaces magic numbers with
  named, validated values; no Strategy hierarchy is needed for three identical
  capacity checks.
- **Critical section**: The lock ensures the check-and-decrement behaves as one
  operation when callers arrive concurrently.

## 5. Class & Interaction Blueprint

```text
Caller
  |
  | add_car(1 | 2 | 3)
  v
+---------------------------------------------+
| ParkingSystem                               |
| - _available_spots: dict[VehicleType, int]  |
| - _lock: Lock                               |
|                                             |
| + add_car(vehicle_type: int) -> bool        |
+---------------------+-----------------------+
                      |
                      | validates and resolves
                      v
               +--------------+
               | VehicleType  |
               | BIG=1        |
               | MEDIUM=2     |
               | SMALL=3      |
               +--------------+

add_car flow: validate -> acquire lock -> check capacity -> decrement if free
             -> release lock -> return success/failure
```

## Interview Follow-Up Curveballs

1. **What if a car may use a larger space when its own size is full?**
   - We would make the permitted-size ordering explicit (for example, small cars
     may use medium or big spaces) and reserve from the smallest eligible
     available class. The same lock still protects the search and reservation;
     the input contract and tests would change to define the exact preference.
2. **What if cars need to leave and free their original space?**
   - Add a parking ticket that records the allocated `VehicleType`, and provide
     a synchronized departure operation that validates the ticket before
     increasing that class's count. Tracking ticket identity prevents a caller
     from freeing a space twice.
3. **What if this garage runs across multiple processes or machines?**
   - A process-local `Lock` no longer coordinates all reservations. Move the
     check-and-decrement into a shared transactional store or a service with an
     atomic reservation operation, and define recovery behavior for failed
     requests.
