import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import String
import math

class ObstacleDetector(Node):
    def __init__(self):
        super().__init__('obstacle_detector')
        self.sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback, 
            10,
        )

        #create and publish to topic: "/obstacle_warning"
        self.pub = self.create_publisher(String, '/obstacle_warning', 10)
        
        self.threshold = 0.5 # meters

    def scan_callback(self, msg: LaserScan):
        n = len(msg.ranges)
        
        # Grab the forward arc: center index ± 20 rays (~±20 degrees)
        front_arc = msg.ranges[n//2 - 20 : n//2 + 20]
        
        # Filter invalid readings
        front_valid = [r for r in front_arc
                       if msg.range_min < r < msg.range_max]
        
        if front_valid and min(front_valid) <= self.threshold:
            out = String()
            out.data = f'OBSTACLE at {min(front_valid):.2f}m'
            self.pub.publish(out)
            self.get_logger().warn(out.data)

def main():
    rclpy.init()
    node = ObstacleDetector()
    rclpy.spin(node)

if __name__ == '__main__':
    main()