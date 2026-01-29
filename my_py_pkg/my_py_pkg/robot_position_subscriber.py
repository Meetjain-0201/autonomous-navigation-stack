import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotSubscriber(Node):
    def __init__(self):
        super().__init__('robot_position_subscriber')
        self.subscription = self.create_subscription(String, 'robot_position', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info(f"Received: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = RobotSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

"""
Publisher sends messages periodically

Subscriber listens for messages and reacts

ROS2 nodes communicate over topics

Timer makes things periodic

Logger prints info

Queue size handles slow subscribers
"""