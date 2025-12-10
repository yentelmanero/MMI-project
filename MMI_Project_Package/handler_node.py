import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, String
import serial
import time

class HandlerNode(Node):
    def __init__(self):
        super().__init__('handler_node')

        # --- SERIAL ---
        self.ser = serial.Serial('/dev/ttyACM0', 115200, timeout=0.05)
        time.sleep(2)

        # --- PUBLISHERS ---
        self.pub_button = self.create_publisher(Bool, 'button_pressed', 10)
        self.pub_latch = self.create_publisher(String, 'latch_state', 10)
        self.pub_range = self.create_publisher(Bool, 'in_range', 10)

        # --- SUBSCRIBERS ---
        self.sub_motor = self.create_subscription(String, 'motor_command', self.motor_cb, 10)
        self.sub_led = self.create_subscription(Bool, 'led_command', self.led_cb, 10)

        # Timer to poll serial
        self.timer = self.create_timer(0.02, self.read_serial)

    # ---------------------------
    # Arduino -> ROS2
    # ---------------------------
    def read_serial(self):
        while self.ser.in_waiting:
            line = self.ser.readline().decode().strip()

            if line.startswith("BUTTON:"):
                pressed = line.endswith("1")
                self.pub_button.publish(Bool(data=pressed))

            elif line.startswith("LATCH:"):
                released = line.endswith("1")
                state = "released" if released else "latched"
                self.pub_latch.publish(String(data=state))

            elif line.startswith("RANGE:"):
                dist = int(line.split(":")[1])
                self.pub_range.publish(Bool(data=(dist < 100)))

    # ---------------------------
    # ROS2 -> Arduino
    # ---------------------------
    def motor_cb(self, msg):
        cmd = msg.data.upper()
        if cmd in ("RELEASE", "RESET"):
            self.ser.write(f"{cmd}\n".encode())

    def led_cb(self, msg):
        value = 1 if msg.data else 0
        self.ser.write(f"LED:{value}\n".encode())


def main():
    rclpy.init()
    rclpy.spin(HandlerNode())
    rclpy.shutdown()

if __name__ == "__main__":
    main()
