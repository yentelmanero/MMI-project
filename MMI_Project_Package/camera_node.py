#!/usr/bin/env python3
"""camera_node.py
Publishes std_msgs/String on 'gesture' when a simple motion-based gesture is detected
or when the user presses 'f'. Uses OpenCV. Topic: 'gesture'
"""
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import cv2
import numpy as np

class CameraNode(Node):
    def __init__(self):
        super().__init__('camera_node')
        self.pub = self.create_publisher(String, 'gesture', 10)
        self.timer = self.create_timer(0.03, self.timer_callback)
        self.cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
        # Force uncompressed YUYV
        self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

    def timer_callback(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().warning('Camera frame not available')
            return

        # --- open palm detection ---
        if self.detect_open_palm(frame):
            msg = String()
            msg.data = 'fire'
            self.pub.publish(msg)
            self.get_logger().info('Gesture: fire (open palm detected)')
            return

        #cv2.imshow('camera (press f to fire, q to quit)', frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('f'):
            msg = String()
            msg.data = 'fire'
            self.pub.publish(msg)
            self.get_logger().info('Gesture: fire (keypress)')
        elif key == ord('q'):
            self.get_logger().info('Quitting camera node')
            rclpy.shutdown()

    def destroy_node(self):
        try:
            self.cap.release()
            cv2.destroyAllWindows()
        except Exception:
            pass
        super().destroy_node()


    def detect_open_palm(self, frame):
        """Return True if an open palm is detected in the frame."""

        # Convert to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Basic skin color range (tunable!)
        lower = np.array([0, 30, 60])
        upper = np.array([20, 150, 255])

        mask = cv2.inRange(hsv, lower, upper)
        mask = cv2.GaussianBlur(mask, (7, 7), 0)

        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(contours) == 0:
            return False

        # Largest contour = hand
        cnt = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(cnt)
        if area < 5000:   # too small to be a hand
            return False

        # Convex hull + defects
        hull = cv2.convexHull(cnt, returnPoints=False)
        if hull is None or len(hull) < 3:
            return False

        defects = cv2.convexityDefects(cnt, hull)
        if defects is None:
            return False

        # Count number of finger gaps (convexity defects)
        finger_gaps = 0
        for i in range(defects.shape[0]):
            s, e, f, depth = defects[i, 0]
            if depth > 8000:  # depth threshold for finger separation
                finger_gaps += 1

        # open palm usually has 4–5 gaps
        return finger_gaps >= 3


def main(args=None):
    rclpy.init(args=args)
    node = CameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()