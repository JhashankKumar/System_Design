# Problem 04: Design a Tennis Scoring System

## 1. The Core Problem in Plain English

A tennis game does not count points like ordinary arithmetic. The first points
are called love, 15, 30, and 40, after which a player must lead by two; a tie at
40 is deuce, and a one-point lead is advantage. It is like a small state machine:
the next point changes a score, but whether it ends the game depends on the
current score too.

## 2. Clarifying Questions & Locked Constraints

1. This models one singles game between two distinct named players, not sets,
   tie-breaks, doubles, serving order, or match statistics.
2. A point is awarded by player name. Unknown names are rejected and a completed
   game cannot accept more points.
3. Scores follow standard advantage-game rules: 0/15/30/40, deuce, advantage,
   then game after a two-point lead at or beyond 40.
4. Score display is a read-only string (`"30 - 15"`, `"Deuce"`,
   `"Advantage Alice"`, or `"Game: Alice"`); winner is available separately.
5. Calls are serialized with a `threading.Lock`; this protects the internal
   point counts and terminal winner from concurrent score updates.

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Store integer point totals and derive tennis labels

- **Decision**: Keep a count for each player and calculate the display from
  those counts when requested.
- **Alternatives Considered**: Store `"15"`/`"30"`/`"40"` strings; update a
  collection of explicit named score states on every point.
- **Why Rejected**: Strings make arithmetic and deuce comparison awkward.
  Explicit state transitions can work, but are more code than needed for a
  single game; deriving display keeps one source of truth.

### Decision 2: Resolve the winner from the two-point margin

- **Decision**: After each point, if either player has at least four points and
  leads by two, mark that player as winner.
- **Alternatives Considered**: Hard-code special cases for 40-love, deuce,
  advantage, and advantage loss.
- **Why Rejected**: One invariant handles every deuce cycle and avoids an
  ever-growing branch table. The point names remain a presentation concern.

### Decision 3: Keep a small domain API

- **Decision**: `TennisGame` owns point awards, score display, and winner state.
- **Alternatives Considered**: Separate player score objects, umpire, match,
  set, and game hierarchies.
- **Why Rejected**: The scope is one game; extra objects would mostly forward
  calls without owning independent rules. Those abstractions can be introduced
  when match/set rules arrive.

### Decision 4: Make scoring operations thread-safe

- **Decision**: Guard point updates and score snapshots with one lock.
- **Alternatives Considered**: Rely on callers to serialize all scoring.
- **Why Rejected**: A simultaneous point and winner check could otherwise
  observe a partial transition. The small critical section is easy to audit.

## 4. Design Patterns Used

- **State-machine thinking**: the point totals determine ordinary, deuce,
  advantage, or completed-game behavior.
- **Encapsulation**: callers cannot directly edit point counts or winner state.
- **Derived view**: display strings are computed from the model rather than
  stored as a second, potentially inconsistent state.
- No Strategy hierarchy is useful while there is only one scoring rule set.

## 5. Class & Interaction Blueprint

```text
Caller --award_point("Alice")--> TennisGame
                                      |
                           validate player / game open
                                      |
                         increment point count atomically
                                      |
                       check >= 4 and lead >= 2
                         /                     \
                  still playing             Winner set
                         \                     /
                          score() derives display

TennisGame: players, points, winner, lock
```

## Interview Follow-Up Curveballs

1. **What if the game uses no-ad scoring, where the next point after deuce
   wins?** Make the scoring rule a policy or an explicit game configuration.
   The point-count model remains usable, but the terminal condition changes
   from a two-point margin to the no-ad rule.
2. **What if the system must score tie-breaks and full matches?** Introduce
   `TennisSet` and `TennisMatch` aggregates that compose games and apply their
   own completion rules. Keep this class focused on a single ordinary game.
3. **What if points arrive from unreliable electronic line calls?** Give each
   point event an idempotency key and persist an ordered event log. The current
   in-memory lock prevents local races, not duplicate delivery or restart loss.
