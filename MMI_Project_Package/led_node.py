import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String

class LedNode(Node):
    def __init__(self):
        super().__init__('led_node')

        self.in_range = False
        self.latch_released = False

        self.sub_range = self.create_subscription(Bool, 'in_range', self.range_cb, 10)
        self.sub_latch = self.create_subscription(String, 'latch_state', self.latch_cb, 10)

        self.pub_led = self.create_publisher(Bool, 'led_command', 10)

    def range_cb(self, msg):
        self.in_range = msg.data
        self.update_led()

    def latch_cb(self, msg):
        self.latch_released = (msg.data == "released")
        self.update_led()

    def update_led(self):
        led_on = self.in_range and not self.latch_released
        self.pub_led.publish(Bool(data=led_on))

def main():
    rclpy.init()
    rclpy.spin(LedNode())
    rclpy.shutdown()
