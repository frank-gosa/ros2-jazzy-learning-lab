import importlib.util
import math
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace as NS
import unittest
from unittest.mock import patch

SOURCE = (Path(__file__).resolve().parents[1] / "ros2_ws" / "src"
          / "learning_nodes" / "learning_nodes")


class FakeNode:
    def __init__(self, name):
        self.name = name
        self.params = {}
        self.messages = []
        self.logs = []
        self.seconds = 0

    def create_publisher(self, msg_type, topic, depth):
        return NS(publish=self.messages.append, topic=topic)

    def create_subscription(self, msg_type, topic, callback, depth):
        return NS(topic=topic, callback=callback)

    def create_timer(self, period, callback):
        return NS(period=period, callback=callback)

    def get_clock(self):
        return NS(now=lambda: FakeTime(self.seconds))

    def get_logger(self):
        return NS(info=self.logs.append)

    def declare_parameter(self, key, value):
        self.params[key] = 2 if key == "max_points" else value

    def get_parameter(self, key):
        return NS(value=self.params[key])


class FakeTime:
    def __init__(self, seconds):
        self.seconds = seconds

    def __sub__(self, other):
        return NS(nanoseconds=(self.seconds - other.seconds) * 1e9)


class Twist:
    def __init__(self):
        self.linear = NS(x=0)
        self.angular = NS(z=0)


def load_node(name):
    modules = {}
    for package in ("rclpy", "geometry_msgs", "nav_msgs", "std_msgs"):
        modules[package] = ModuleType(package)
    for name_, attrs in {
        "rclpy.node": {"Node": FakeNode},
        "geometry_msgs.msg": {"Twist": Twist, "PoseStamped": NS},
        "nav_msgs.msg": {"Odometry": NS, "Path": NS},
        "std_msgs.msg": {"String": NS},
    }.items():
        mod = ModuleType(name_)
        mod.__dict__.update(attrs)
        modules[name_] = mod
    spec = importlib.util.spec_from_file_location(name, SOURCE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, modules):
        spec.loader.exec_module(module)
    return module


class NodeCallbackTests(unittest.TestCase):
    def test_talker_and_listener(self):
        talker = load_node("talker").Talker()
        listener = load_node("listener").Listener()
        self.assertEqual(talker.timer.period, 1.0)
        self.assertEqual(talker.publisher.topic, listener.subscription.topic)
        for _ in range(3):
            talker.tick()
        for message in talker.messages:
            listener.receive(message)
        self.assertEqual(listener.logs, ["ROS2 message 0", "ROS2 message 1", "ROS2 message 2"])

    def test_figure_eight_switch(self):
        node = load_node("figure_eight").FigureEight()
        node.tick()
        node.seconds = 2 * math.pi / 1.5 + 0.1
        node.tick()
        node.seconds *= 2
        node.tick()
        self.assertEqual([m.linear.x for m in node.messages], [2.0] * 3)
        self.assertEqual([m.angular.z for m in node.messages], [1.5, -1.5, 1.5])

    def test_path_limit_and_frame_change(self):
        node = load_node("path_publisher").PathPublisher()
        for x in range(3):
            node.receive(NS(header=NS(frame_id="odom"), pose=NS(pose=NS(x=x))))
        self.assertEqual([p.pose.x for p in node.messages[-1].poses], [1, 2])
        node.receive(NS(header=NS(frame_id="map"), pose=NS(pose=NS(x=7))))
        self.assertEqual(node.messages[-1].header.frame_id, "map")
        self.assertEqual([p.pose.x for p in node.messages[-1].poses], [7])
