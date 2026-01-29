import sys
from pathlib import Path
import os

import rclpy
from rclpy.node import Node
from perception_interfaces.msg import DetectedObject

import cv2
import torch

YOLO_PATH = Path.home() / "ros2_ws" / "src" / "yolov7"
sys.path.append(str(YOLO_PATH))

from models.experimental import attempt_load


class YoloPerceptionNode(Node):

    def __init__(self):
        super().__init__('yolo_perception_node')

        self.publisher_ = self.create_publisher(
            DetectedObject,
            'detected_object',
            10
        )

        self.image_path = "/home/meet/ros2_ws/src/perception_node/images/test.jpg"

        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'

        self.model = attempt_load(
            str(YOLO_PATH / "yolov7.pt"),
            map_location=self.device
        )
        self.model.eval()
        self.names = self.model.names

        self.timer = self.create_timer(2.0, self.run_detection)

        self.get_logger().info('YOLOv7 perception node started')

    def run_detection(self):
        img = cv2.imread(self.image_path)
        if img is None:
            self.get_logger().error('Image not found')
            return

        results = self.model(img)
        detections = results.xyxy[0]

        if len(detections) == 0:
            self.get_logger().info('No objects detected')
            return

        x1, y1, x2, y2, conf, cls = detections[0]
        cx = float((x1 + x2) / 2)
        cy = float((y1 + y2) / 2)

        msg = DetectedObject()
        msg.class_name = self.names[int(cls)]
        msg.distance = 2.5
        msg.bbox_center_x = cx
        msg.bbox_center_y = cy

        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Detected {msg.class_name} at {msg.distance} m'
        )


def main(args=None):
    rclpy.init(args=args)
    node = YoloPerceptionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
