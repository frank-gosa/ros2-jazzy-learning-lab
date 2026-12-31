import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class FigureEight(Node):
    def __init__(self):
        super().__init__('figure_eight')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.start = self.get_clock().now()
        self.timer = self.create_timer(0.05, self.tick)

    def tick(self):
        duration = (self.get_clock().now() - self.start).nanoseconds / 1e9
        period = 2 * math.pi / 1.5
        msg = Twist()
        msg.linear.x = 2.0
        msg.angular.z = 1.5 if int(duration / period) % 2 == 0 else -1.5
        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = FigureEight()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.publisher.publish(Twist())
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()
