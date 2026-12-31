from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum
import threading

Coordinate = tuple[int, int]


@dataclass(frozen=True)
class Grid:
    width: int
    height: int
    obstacles: frozenset[Coordinate] = frozenset()

    def __post_init__(self) -> None:
        if type(self.width) is not int or self.width <= 0:
            raise ValueError("Grid width must be a positive integer.")
        if type(self.height) is not int or self.height <= 0:
            raise ValueError("Grid height must be a positive integer.")
        try:
            obstacles = frozenset(self.obstacles)
        except TypeError as error:
            raise ValueError("Obstacles must be an iterable of coordinates.") from error
        for coordinate in obstacles:
            if (
                not isinstance(coordinate, tuple)
                or len(coordinate) != 2
                or any(type(value) is not int for value in coordinate)
            ):
                raise ValueError("Each obstacle must be an (x, y) integer coordinate.")
            x, y = coordinate
            if not (0 <= x < self.width and 0 <= y < self.height):
                raise ValueError("Obstacle is outside the grid.")
        object.__setattr__(self, "obstacles", obstacles)

    def contains(self, coordinate: Coordinate) -> bool:
        x, y = coordinate
        return 0 <= x < self.width and 0 <= y < self.height


class Direction(IntEnum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3

    @property
    def vector(self) -> Coordinate:
        return ((0, 1), (1, 0), (0, -1), (-1, 0))[int(self)]


@dataclass(frozen=True)
class RobotState:
    position: Coordinate
    direction: Direction


class RobotSimulator:
    """Execute atomic batches of one-cell movement and quarter-turn commands."""

    _COMMANDS = frozenset("FBLR")

    def __init__(
        self,
        grid: Grid,
        start: Coordinate = (0, 0),
        direction: Direction = Direction.NORTH,
    ) -> None:
        if not isinstance(grid, Grid):
            raise ValueError("grid must be a Grid.")
        if (
            not isinstance(start, tuple)
            or len(start) != 2
            or any(type(value) is not int for value in start)
        ):
            raise ValueError("Start must be an (x, y) integer coordinate.")
        if not grid.contains(start) or start in grid.obstacles:
            raise ValueError("Robot must start on an unblocked grid cell.")
        if not isinstance(direction, Direction):
            raise ValueError("direction must be a Direction.")

        self._grid = grid
        self._position = start
        self._direction = direction
        self._lock = threading.Lock()

    def execute(self, commands: str) -> RobotState:
        if not isinstance(commands, str) or any(
            command not in self._COMMANDS for command in commands
        ):
            raise ValueError("Commands may contain only F, B, L, and R.")

        # Decision 3: Validate all commands before applying an atomic batch.
        with self._lock:
            for command in commands:
                if command == "R":
                    self._direction = Direction((int(self._direction) + 1) % 4)
                elif command == "L":
                    self._direction = Direction((int(self._direction) - 1) % 4)
                else:
                    distance = 1 if command == "F" else -1
                    dx, dy = self._direction.vector
                    candidate = (
                        self._position[0] + distance * dx,
                        self._position[1] + distance * dy,
                    )
                    if self._grid.contains(candidate) and candidate not in self._grid.obstacles:
                        self._position = candidate
            return RobotState(self._position, self._direction)

    @property
    def state(self) -> RobotState:
        with self._lock:
            return RobotState(self._position, self._direction)


if __name__ == "__main__":
    world = Grid(5, 4, obstacles=frozenset({(2, 1)}))
    robot = RobotSimulator(world)
    print(f"Initial: {robot.state}")
    print(f"After FFRFFL: {robot.execute('FFRFFL')}")
