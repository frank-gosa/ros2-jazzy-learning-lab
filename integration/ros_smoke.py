"""Exercise the installed ROS 2 nodes through actual message transport."""

import math
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry, Path
from rclpy.executors import SingleThreadedExecutor
from rclpy.node import Node

from learning_nodes.figure_eight import FigureEight
from learning_nodes.listener import Listener
from learning_nodes.path_publisher import PathPublisher
from learning_nodes.talker import Talker


class RecordingListener(Listener):
    def __init__(self):
        self.received = []
        super().__init__()

    def receive(self, msg):
        super().receive(msg)
        self.received.append(msg.data)


def wait_until(executor, condition, seconds=15):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        executor.spin_once(timeout_sec=0.1)
        if condition():
            return
    raise AssertionError('Timed out waiting for ROS message')


def main():
    rclpy.init()
    executor = SingleThreadedExecutor()
    nodes = []
    try:
        talker = Talker()
        listener = RecordingListener()
        figure = FigureEight()
        path = PathPublisher()
        probe = Node('learning_lab_smoke_probe')
        nodes.extend([talker, listener, figure, path, probe])
        commands, trajectories = [], []
        probe.create_subscription(Twist, '/turtle1/cmd_vel', commands.append, 10)
        probe.create_subscription(Path, '/robot_path', trajectories.append, 10)
        odom = probe.create_publisher(Odometry, '/diff_drive_controller/odom', 10)
        for node in nodes:
            executor.add_node(node)

        wait_until(executor, lambda: len(listener.received) >= 2)
        assert all(msg.startswith('ROS2 message ') for msg in listener.received)
        wait_until(executor, lambda: any(msg.angular.z > 0 for msg in commands))
        wait_until(executor, lambda: any(msg.angular.z < 0 for msg in commands))
        assert all(math.isclose(msg.linear.x, 2.0) for msg in commands)

        wait_until(executor, lambda: odom.get_subscription_count() > 0)
        for x in (1.0, 2.0, 3.0):
            msg = Odometry()
            msg.header.frame_id = 'odom'
            msg.header.stamp = probe.get_clock().now().to_msg()
            msg.pose.pose.position.x = x
            msg.pose.pose.orientation.w = 1.0
            odom.publish(msg)
            wait_until(executor, lambda: bool(trajectories) and
                       trajectories[-1].poses[-1].pose.position.x == x)
        assert trajectories[-1].header.frame_id == 'odom'
        assert [p.pose.position.x for p in trajectories[-1].poses] == [1.0, 2.0, 3.0]
        print('ROS smoke test passed: String, Twist, Odometry and Path')
    finally:
        for node in nodes:
            executor.remove_node(node)
            node.destroy_node()
        executor.shutdown()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
