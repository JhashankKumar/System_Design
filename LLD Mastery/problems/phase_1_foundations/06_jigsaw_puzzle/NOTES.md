# Problem 06: Design a Jigsaw Puzzle

## 1. The Core Problem in Plain English

A jigsaw puzzle has a fixed board and a finite set of pieces. A piece can be
placed only once, must fit a board position, must expose flat edges on the
outside, and must have complementary edges beside its neighbors. This is like
assembling a small graph: each placed piece imposes constraints on its
neighbors, and the board tracks what remains.

## 2. Clarifying Questions & Locked Constraints

1. The puzzle is a rectangular board with positive row and column counts and a
   finite inventory of uniquely identified pieces.
2. Every piece has four ordered edges: north, east, south, west. Edge kinds are
   `FLAT`, `TAB`, and `BLANK`; a tab mates only with a blank.
3. A piece may be rotated by 0, 90, 180, or 270 degrees clockwise when placed.
   Reflection is not supported.
4. Flat edges must face the board boundary and non-flat edges must face an
   interior neighbor position. Any already-placed neighbor must have a
   complementary touching edge.
5. Placement and removal are serialized with one lock. Failed placement leaves
   inventory and board unchanged; this is a constraint checker, not an
   automatic solver or image recognizer.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Store canonical immutable pieces and rotation on placement

- **Decision**: `PuzzlePiece` is immutable in canonical orientation; a board
  placement stores its chosen quarter-turn count.
- **Alternatives Considered**: Mutate piece edges as they rotate; create four
  copies of every rotated piece.
- **Why Rejected**: Mutation makes repeated placement checks order-dependent.
  Copies multiply inventory state and can accidentally allow the same physical
  piece to be placed more than once.

### Decision 2: Use direct board coordinates and local validation

- **Decision**: Store a two-dimensional placement array and inspect only the
  candidate's four boundaries/neighbors.
- **Alternatives Considered**: Build a general constraint graph; rescan the
  complete board after every move.
- **Why Rejected**: The puzzle is a small rectangular grid, so direct indexing
  is simpler. Local checks take constant time and identify the conflicting
  edge immediately.

### Decision 3: Separate inventory from placements

- **Decision**: Keep the unique piece catalog by ID and a board of optional
  placements; the same catalog object cannot be placed twice.
- **Alternatives Considered**: Remove pieces permanently from a mutable list;
  make pieces themselves track where they are placed.
- **Why Rejected**: A catalog plus placement set keeps identity and availability
  explicit, and supports `remove` without recreating a piece.

### Decision 4: Reject invalid placements rather than auto-solving

- **Decision**: `place` validates one requested coordinate and raises a
  descriptive `ValueError` if it violates a puzzle invariant.
- **Alternatives Considered**: Silently find a different position; implement a
  backtracking solver.
- **Why Rejected**: The caller is the player choosing a location; silently
  moving a piece violates that intent. Solving is a separate, much broader
  algorithmic problem.

## 4. Design Patterns Used

- **Immutable value objects** make canonical piece geometry safe to reuse.
- **Aggregate root / encapsulation**: `JigsawPuzzle` owns inventory, board, and
  all placement invariants.
- **Specification-like checks** validate boundaries and edge compatibility
  before state changes.
- A solver could later use a **backtracking strategy**, but there is no need to
  introduce a strategy interface for a single manual placement API.

## 5. Class & Interaction Blueprint

```text
Caller --place(piece_id, row, col, rotation)--> JigsawPuzzle
                                                    |
                      catalog lookup + coordinate/boundary checks
                                                    |
                    compare touching edges with placed neighbors
                                                    |
                         commit one Placement to board

PuzzlePiece(id, N/E/S/W edges) --rotated view--> Placement(piece, turns)
JigsawPuzzle: catalog, board, active placements, lock
```

## Interview Follow-Up Curveballs

1. **What if pieces have a unique image or edge profile that cannot be reduced
   to tab/blank?** Keep the board aggregate and replace `EdgeKind` compatibility
   with an `EdgeMatcher` policy, possibly backed by geometric profile data.
   Current matching remains a useful first-pass constraint.
2. **What if the game should find a complete solution automatically?** Add a
   solver that searches candidate piece/rotation assignments with backtracking
   and pruning. Keep it separate from the puzzle's `place` invariant checks so
   manual play and solver output use the same validated operation.
3. **What if the puzzle is collaborative over a network?** Persist versioned
   placement commands and apply them with optimistic concurrency or a shared
   transaction. The current lock only serializes threads in one process and
   cannot resolve stale edits from remote clients.
