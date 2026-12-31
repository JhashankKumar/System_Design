# Problem 05: Design a Robot Simulator on a Grid

## 1. The Core Problem in Plain English

A robot receives turn and move commands while navigating a bounded grid. The
important part is not just changing coordinates: a move must respect the
robot's heading, walls, and obstacles. Like a board-game token, its position
and direction form one state, and each command transforms that state according
to clear rules.

## 2. Clarifying Questions & Locked Constraints

1. The grid is a finite rectangle with integer coordinates `0 <= x < width`
   and `0 <= y < height`; north increases `y`, east increases `x`.
2. A robot begins at a valid, unblocked coordinate facing one of the four
   cardinal directions.
3. Commands are `F` (one cell forward), `B` (one cell backward), `L`, and `R`
   (quarter turns). A blocked/out-of-bounds movement is ignored, not an error.
4. `execute(commands)` accepts a string and validates the whole command string
   before applying any command, so a typo cannot leave a partial run applied.
5. Grid geometry is immutable after construction. A lock makes a command batch
   atomic relative to other calls on the same robot.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Store grid dimensions and obstacles as immutable values

- **Decision**: `Grid` owns positive width/height and a `frozenset` of blocked
  coordinates.
- **Alternatives Considered**: A mutable matrix; represent only walls implicitly
  with a coordinate lookup service.
- **Why Rejected**: A set gives direct obstacle membership checks without
  allocating a matrix proportional to the board. Immutable geometry avoids
  races with movement.

### Decision 2: Represent direction with an enum and vectors

- **Decision**: `Direction` is ordered clockwise, and each direction maps to a
  `(dx, dy)` vector.
- **Alternatives Considered**: Repeated direction `if/elif` branches; store
  degrees as arbitrary integers.
- **Why Rejected**: Enum order makes quarter turns modular arithmetic, and
  integer vectors make forward/backward movement uniform. Arbitrary degrees
  would admit invalid headings.

### Decision 3: Prevalidate command batches, then execute under the robot lock

- **Decision**: Reject any unknown command before state changes; apply valid
  commands sequentially while holding one `threading.Lock`.
- **Alternatives Considered**: Validate as each command runs; lock each move.
- **Why Rejected**: Incremental validation can produce partial effects on a
  typo. Per-command locking lets another caller interleave a batch and makes
  the observable path surprising.

### Decision 4: Treat blocked movement as a no-op

- **Decision**: Keep position unchanged when the next coordinate is outside the
  board or in an obstacle; still allow subsequent commands.
- **Alternatives Considered**: Raise an exception and stop the batch; wrap
  around grid edges.
- **Why Rejected**: No-op is predictable for a simple simulator and mirrors a
  physical robot blocked by a wall. Wrapping changes the domain; exceptions
  would make harmless boundary commands exceptional.

## 4. Design Patterns Used

- **Value objects**: `Grid` and `Direction` describe fixed geometry and heading.
- **Command interpretation**: `RobotSimulator` maps the compact command
  vocabulary to state transitions; a full Command class hierarchy would be
  excessive for four single-character commands.
- **Encapsulation** keeps callers from setting an out-of-bounds position.
- **Atomic batch operation** provides a clear concurrency boundary.

## 5. Class & Interaction Blueprint

```text
Caller --execute("FFR")--> RobotSimulator --consults--> Grid
                                  |                       |
                           position + heading       bounds + obstacles
                                  |
                      translate / rotate / no-op
                                  |
                         position, direction

Direction: NORTH -> EAST -> SOUTH -> WEST -> NORTH
```

## Interview Follow-Up Curveballs

1. **What if robots can move multiple cells or have a variable speed?** Let a
   movement command carry a validated distance and apply the one-cell rule
   repeatedly, stopping at the first blocked cell. Keep a batch atomic if
   partial movement on collision is not intended.
2. **What if the map can change while robots are moving?** Replace immutable
   grid data with a synchronized map service and define a transaction boundary
   across obstacle checks and position updates; otherwise a newly added wall
   can race with a move.
3. **What if several robots share one world and must not collide?** Move
   occupancy and movement arbitration into a shared `World` aggregate that
   reserves the destination cell atomically. A robot-local lock cannot prevent
   two separate robots entering the same square.
