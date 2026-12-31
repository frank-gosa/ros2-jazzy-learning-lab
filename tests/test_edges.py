import unittest
from robotics_algorithms import differential_odometry, shortest_path, turn_to_goal


class EdgeTests(unittest.TestCase):
    def test_same_cell(self):
        self.assertEqual(shortest_path(3, 3, (0, 0), (0, 0), []), 0)

    def test_blocked_goal(self):
        self.assertEqual(shortest_path(3, 3, (0, 0), (2, 2), [(2, 2)]), -1)

    def test_straight_odometry(self):
        self.assertEqual(differential_odometry(0, 0, 0, 8, 8, 100), (8, 0, 0))

    def test_invalid_wheelbase(self):
        with self.assertRaises(ValueError):
            differential_odometry(0, 0, 0, 8, 8, 0)

    def test_turn_wrap(self):
        self.assertEqual(turn_to_goal(0, 0, 270, 1, 0), (1, 90))
