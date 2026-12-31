import unittest

from solution import Direction, Grid, RobotSimulator


class TestRobotSimulator(unittest.TestCase):
    def test_forward_backward_and_clockwise_turns(self) -> None:
        robot = RobotSimulator(Grid(5, 5))
        state = robot.execute("FFRFF")
        self.assertEqual(state.position, (2, 2))
        self.assertIs(state.direction, Direction.EAST)
        state = robot.execute("RBR")
        self.assertEqual(state.position, (2, 3))
        self.assertIs(state.direction, Direction.WEST)

    def test_boundary_and_obstacle_movement_are_no_ops(self) -> None:
        robot = RobotSimulator(Grid(3, 3, obstacles=frozenset({(0, 1)})))
        self.assertEqual(robot.execute("F").position, (0, 0))
        self.assertEqual(robot.execute("L").direction, Direction.WEST)
        self.assertEqual(robot.execute("F").position, (0, 0))
        self.assertEqual(robot.execute("RFF").position, (0, 0))

    def test_invalid_batch_does_not_apply_partial_changes(self) -> None:
        robot = RobotSimulator(Grid(4, 4))
        before = robot.state
        with self.assertRaises(ValueError):
            robot.execute("FRX")
        self.assertEqual(robot.state, before)
        with self.assertRaises(ValueError):
            robot.execute(None)

    def test_constructor_rejects_invalid_geometry_and_start(self) -> None:
        for args in ((0, 2), (2, -1), (True, 2)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                Grid(*args)
        with self.assertRaises(ValueError):
            Grid(2, 2, obstacles=frozenset({(2, 0)}))
        grid = Grid(2, 2, obstacles=frozenset({(1, 1)}))
        for start in ((-1, 0), (2, 0), (1, 1)):
            with self.subTest(start=start), self.assertRaises(ValueError):
                RobotSimulator(grid, start)
        with self.assertRaises(ValueError):
            RobotSimulator(Grid(2, 2), direction=1)

    def test_turning_full_circle_and_empty_command(self) -> None:
        robot = RobotSimulator(Grid(1, 1))
        self.assertEqual(robot.execute("RRRR").direction, Direction.NORTH)
        self.assertEqual(robot.execute("").position, (0, 0))


if __name__ == "__main__":
    unittest.main()
