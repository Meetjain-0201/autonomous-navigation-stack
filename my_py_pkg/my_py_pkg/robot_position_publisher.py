import rclpy #ros python client library
from rclpy.node import Node
from std_msgs.msg import String #ros2 messages

class RobotPublisher(Node): #class that inherits from node
    def __init__(self): #constructor function
        super().__init__('robot_position_publisher') #Calls the parent Node class constructor. name of the node
        self.publisher_ = self.create_publisher(String, 'robot_position', 10) #publisher object, string ->topic->10messages
        self.timer = self.create_timer(1.0, self.publish_position) #so this runs once every second → function to call each time.
        self.counter = 0

    def publish_position(self):
        msg = String() #Create a new String message object.
        msg.data = f"Robot at station {self.counter % 5}" #Fill the message with a string.% 5 → simulates cycling between 5 stations.
        self.publisher_.publish(msg) #send the message on the robot_position topic
        self.get_logger().info(f"Published: {msg.data}")
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)  #Initializes the ROS2 Python library.
    node = RobotPublisher() #Create an instance of our node class.
    rclpy.spin(node) #Keeps the node alive.
    node.destroy_node() #Cleanly shuts down the node.
    rclpy.shutdown() #Cleans up ROS2 resources before exiting.
    
if __name__ == '__main__':
    main()
