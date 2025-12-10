import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MotorNode(Node):
    def __init__(self):
        super().__init__('motor_node')

        self.sub_gesture = self.create_subscription(String, 'gesture', self.gesture_cb, 10)
        self.pub_cmd = self.create_publisher(String, 'motor_command', 10)

    def gesture_cb(self, msg):
        if msg.data.lower() == "fire":
            self.pub_cmd.publish(String(data="RELEASE"))

def main():
    rclpy.init()
    rclpy.spin(MotorNode())
    rclpy.shutdown()

if __name__ == "__main__":
    main()
