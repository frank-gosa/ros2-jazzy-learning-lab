# Local verification

Date: 2026-12-31

Environment: Windows, Python 3.13.0.

| Check | Result |
| --- | --- |
| Algorithm and boundary-condition tests | 12 passed |
| ROS node callback tests with test doubles | 3 passed |
| ROS package metadata and syntax tests | 2 passed |
| Python source parsing | 13 files |
| Standalone example | Exit code 0 |

Commands:

```powershell
python -m unittest discover -s tests -v
python demo.py
python -m py_compile integration/ros_smoke.py
```

Example output:

```text
Heading: S
Positions: {'R1': (4, 0), 'R2': (2, 0)}
Collision: True
BFS distance: 8
Task assignment: [1, 1, 2] total distance: 6
Odometry (mm, rad): 12.50 0.31 0.05
Target: distance=5.10, turn=-28.69 deg
```

The local test suite uses Python test doubles for rclpy callbacks. The separate `ros-jazzy` CI job is the runtime validation path for the installed ROS package and DDS message transport.
