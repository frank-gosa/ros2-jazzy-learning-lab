import unittest
from robotics_algorithms import *

class RoboticsTests(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(final_heading("N", "RRF"), "S")
        self.assertEqual(final_heading("E", "LFFRBLL"), "W")

    def test_move(self):
        self.assertEqual(move_robots({"R1":(0,0),"R2":(10,10)},
            [("R1","UP",3),("R2","RIGHT",2),("R1","LEFT",1)]),
            {"R1":(-1,3),"R2":(12,10)})

    def test_collision(self):
        self.assertFalse(collision_detected({"R1":(0,0),"R2":(1,1)},
            [("R1","UP",1),("R2","DOWN",1),("R1","RIGHT",1),("R2","LEFT",1)]))
        self.assertTrue(collision_detected({"R1":(0,0),"R2":(0,1)},
            [("R1","UP",1)]))
        self.assertTrue(collision_detected({"R1":(0,0),"R2":(2,0)},
            [("R1","RIGHT",4)]))

    def test_bfs(self):
        self.assertEqual(shortest_path(5,5,(0,0),(4,4),[(1,1),(2,2),(3,3)]),8)
        self.assertEqual(shortest_path(5,5,(0,0),(4,4),[(1,1),(2,2),(3,3),(4,3),(3,4)]),-1)

    def test_assignment(self):
        self.assertEqual(assign_tasks([(0,0),(2,2)],[(1,1),(2,0),(3,3)]),([1,1,2],6))
        self.assertEqual(assign_tasks([(0,0),(1,1),(5,5)],[(2,2),(3,3),(1,0),(6,6)]),([2,2,1,3],7))

    def test_odometry(self):
        result = differential_odometry(0,0,0,10,15,100)
        self.assertEqual(tuple(f"{v:.2f}" for v in result),("12.50","0.31","0.05"))

    def test_turn(self):
        self.assertEqual(tuple(f"{v:.2f}" for v in turn_to_goal(1,4,40,6,5)),("5.10","-28.69"))

if __name__ == "__main__":
    unittest.main()
