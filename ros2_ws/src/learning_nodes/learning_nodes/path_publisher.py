from collections import deque
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry, Path
from geometry_msgs.msg import PoseStamped

class PathPublisher(Node):
    def __init__(self):
        super().__init__('learning_path_publisher')
        self.declare_parameter('odom_topic', '/diff_drive_controller/odom')
        self.declare_parameter('max_points', 1000)
        limit = max(1, self.get_parameter('max_points').value)
        self.poses = deque(maxlen=limit)
        self.publisher = self.create_publisher(Path, '/robot_path', 10)
        self.subscription = self.create_subscription(
            Odometry, self.get_parameter('odom_topic').value, self.receive, 10)
        self.frame = None

    def receive(self, msg):
        if self.frame != msg.header.frame_id:
            self.poses.clear()
            self.frame = msg.header.frame_id
        pose = PoseStamped()
        pose.header = msg.header
        pose.pose = msg.pose.pose
        self.poses.append(pose)
        path = Path()
        path.header = msg.header
        path.poses = list(self.poses)
        self.publisher.publish(path)

def main(args=None):
    rclpy.init(args=args)
    node = PathPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
