# ~/ros2_ws/src/minicar_bringup/minicar_bringup/scan_reader.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class ScanReader(Node):
    def __init__(self):
        super().__init__('scan_reader')
        self.sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10  # QoS queue depth
        )

    def scan_callback(self, msg: LaserScan):
        # How many rays total?
        n = len(msg.ranges)
        
        # Distance straight ahead (index at angle=0)
        # angle_min is usually -pi, so forward is at index n//2
        forward_idx = n // 2
        forward_dist = msg.ranges[forward_idx]
        
        # Filter out inf/nan (no return = inf on RPLIDAR A1)
        valid = [r for r in msg.ranges 
                 if msg.range_min < r < msg.range_max]
        
        if valid:
            self.get_logger().info(
                f'Forward: {forward_dist:.2f}m | '
                f'Closest: {min(valid):.2f}m | '
                f'Valid rays: {len(valid)}/{n}'
            )

def main():
    rclpy.init()
    node = ScanReader()
    rclpy.spin(node)

if __name__ == '__main__':
    main()