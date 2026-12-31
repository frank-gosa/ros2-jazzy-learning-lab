from robotics_algorithms import (
    assign_tasks,
    collision_detected,
    differential_odometry,
    final_heading,
    move_robots,
    shortest_path,
    turn_to_goal,
)


def main():
    robots = {"R1": (0, 0), "R2": (2, 0)}
    commands = [("R1", "RIGHT", 4)]
    print("Heading:", final_heading("N", "RR"))
    print("Positions:", move_robots(robots, commands))
    print("Collision:", collision_detected(robots, commands))
    print("BFS distance:", shortest_path(5, 5, (0, 0), (4, 4), [(2, 2)]))
    order, cost = assign_tasks([(0, 0), (2, 2)], [(1, 1), (2, 0), (3, 3)])
    print("Task assignment:", order, "total distance:", cost)
    pose = differential_odometry(0, 0, 0, 10, 15, 100)
    print("Odometry (mm, rad):", " ".join(f"{v:.2f}" for v in pose))
    distance, turn = turn_to_goal(1, 4, 40, 6, 5)
    print(f"Target: distance={distance:.2f}, turn={turn:.2f} deg")


if __name__ == "__main__":
    main()
