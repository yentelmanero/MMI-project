import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String

class ButtonNode(Node):
    def __init__(self):
        super().__init__('button_node')

        self.latch_released = False

        self.sub_state = self.create_subscription(String, 'latch_state', self.latch_cb, 10)
        self.sub_button = self.create_subscription(Bool, 'button_pressed', self.button_cb, 10)

        self.pub_cmd = self.create_publisher(String, 'motor_command', 10)

    def latch_cb(self, msg):
        self.latch_released = (msg.data == "released")

    def button_cb(self, msg):
        if msg.data:  # pressed
            if self.latch_released:
                self.pub_cmd.publish(String(data="RESET"))
            else:
                self.pub_cmd.publish(String(data="RELEASE"))

def main():
    rclpy.init()
    rclpy.spin(ButtonNode())
    rclpy.shutdown()
