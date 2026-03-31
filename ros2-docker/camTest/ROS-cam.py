import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


STREAM_URL = "rtsp://ipgguest:Ipgguest123!$@10.152.9.147/axis-media/media.amp?"


class IPCameraPublisher(Node):
    def __init__(self):
        super().__init__("ip_camera_publisher")

        self.publisher_ = self.create_publisher(Image, "/camera/image_raw", 10)
        self.bridge = CvBridge()

        self.cap = cv2.VideoCapture(STREAM_URL)
        if not self.cap.isOpened():
            self.get_logger().error("Failed to open camera stream")
            raise RuntimeError("Could not open RTSP stream")

        # Publish at about 30 Hz
        self.timer = self.create_timer(1.0 / 30.0, self.publish_frame)
        self.get_logger().info("Connected to camera and publishing to /camera/image_raw")

    def publish_frame(self):
        ret, frame = self.cap.read()

        if not ret:
            self.get_logger().warning("Failed to grab frame")
            return

        # Convert OpenCV BGR image to ROS Image message
        msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
        self.publisher_.publish(msg)

    def destroy_node(self):
        if hasattr(self, "cap") and self.cap.isOpened():
            self.cap.release()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = IPCameraPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()