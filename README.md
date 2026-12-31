# ROS 2 Jazzy Learning Lab

Robotics algorithms and ROS 2 node exercises covering grid planning, task allocation, differential-drive odometry, topic communication and trajectory visualization. The exercises use Python and target ROS 2 Jazzy on Ubuntu 24.04. Each algorithm has a standalone example, while the ROS workspace groups the four nodes in one ament_python package.

## Quick start

From the repository root, run the algorithm examples and local tests:

```bash
python3 demo.py
python3 -m unittest discover -s tests -v
```

The odometry example uses wheel travel of 10 mm and 15 mm, with a 100 mm wheelbase. Its output is:

```text
Odometry (mm, rad): 12.50 0.31 0.05
```

## Algorithms

| Function | Purpose |
| --- | --- |
| `final_heading` | Discrete robot orientation |
| `move_robots` | Coordinate updates from motion commands |
| `collision_detected` | Sequential two-robot collision checks along motion segments |
| `shortest_path` | BFS distance on a four-connected obstacle grid |
| `assign_tasks` | Greedy nearest-robot assignment using Manhattan distance |
| `differential_odometry` | Midpoint integration of wheel displacement |
| `turn_to_goal` | Distance and signed heading correction |

Grid indices are zero-based (row, column). Odometry uses a consistent length unit and angles in radians; the target-turn exercise uses degrees.

## ROS 2 workspace

Install ROS 2 Jazzy with its development tools and turtlesim. Build the package:

```bash
source /opt/ros/jazzy/setup.bash
cd ros2_ws
colcon build --packages-select learning_nodes
source install/setup.bash
```

Source the ROS environment and the workspace in each new terminal.

### Topic communication

Run these commands in separate terminals:

```bash
ros2 run learning_nodes talker
ros2 run learning_nodes listener
```

The talker publishes a numbered string once per second on `/send_text`. The listener prints each received message.

### Figure-eight motion

```bash
ros2 run turtlesim turtlesim_node
ros2 run learning_nodes figure_eight
```

The velocity controller alternates the sign of angular velocity after each full circle. It sends velocity commands on `/turtle1/cmd_vel` at 20 Hz.

### Odometry and path

```bash
ros2 run learning_nodes path_publisher
ros2 topic echo /robot_path --once
ros2 topic pub --once /diff_drive_controller/odom nav_msgs/msg/Odometry "{header: {frame_id: odom}, pose: {pose: {position: {x: 1.0}, orientation: {w: 1.0}}}}"
```

Run the three commands in separate terminals, in the order shown. In RViz, add a Path display, select `/robot_path` and set Fixed Frame to `odom`. For a moving robot, connect the node to its odometry topic using the `odom_topic` parameter. The `max_points` parameter controls the number of stored poses.

## Tests

The local suite covers algorithm results, unreachable goals, turn normalization, invalid wheelbase, node callback behavior with test doubles, and ament package metadata. Run it using the standard Python unittest command above. ROS 2 provides the runtime for the node commands.

## Continuous integration

The GitHub Actions workflow runs the Python tests and demo in an Ubuntu job. A second job uses a Jazzy ROS base image, builds `learning_nodes` with colcon, and executes `integration/ros_smoke.py` through real ROS message transport. It checks String messages, the alternating Twist commands and the Odometry-to-Path conversion.

To run the ROS integration check in a sourced Jazzy workspace:

```bash
python3 integration/ros_smoke.py
```

See `VALIDATION.md` for the local verification results.

## Reference

Stepik: [ROS2 — Introduction to Robotics](https://stepik.org/course/221157).
