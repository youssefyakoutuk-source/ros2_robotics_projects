#!/usr/bin/env python3

import os
import cv2
import rclpy

from rclpy.node import Node
from cv_bridge import CvBridge
from ament_index_python.packages import get_package_share_directory

from udemy_ros2_pkg.srv import TurnCamera as TurnCameraSrv


class TurnCameraServer(Node):

    def __init__(self):
        super().__init__('turn_camera_service_server_node')

        self.available_angles = [-30, -15, 0, 15, 30]

        self.bridge = CvBridge()

        self.srv = self.create_service(
            TurnCameraSrv,
            'turn_camera',
            self.return_image
        )

        self.image_directory = os.path.join(
            get_package_share_directory('udemy_ros2_pkg'),
            'opencv_images'
        )

        self.get_logger().info(
            f'Image directory: {self.image_directory}'
        )

    def return_image(self, request, response):

        image = self.get_image(request.degree_turn)

        if image is None:
            self.get_logger().error('Could not load image!')
            return response

        response.image = self.bridge.cv2_to_imgmsg(
            image,
            encoding='bgr8'
        )

        self.get_logger().info(
            f'Returned image for angle: {request.degree_turn}'
        )

        return response

    def get_image(self, angle):

        closest_angle = min(
            self.available_angles,
            key=lambda x: abs(x - angle)
        )

        self.get_logger().info(
            f'Closest available angle: {closest_angle}'
        )

        filename = str(closest_angle) + '.png'

        return self.read_in_image_by_filename(filename)

    def read_in_image_by_filename(self, file_name):

        file_location = os.path.join(
            self.image_directory,
            file_name
        )

        self.get_logger().info(
            f'Loading image: {file_location}'
        )

        image = cv2.imread(file_location)

        if image is None:
            self.get_logger().error(
                f'Could not load image: {file_location}'
            )

        return image


def main(args=None):

    rclpy.init(args=args)

    server_node = TurnCameraServer()

    print("Turn Camera Service Server Running...")

    try:
        rclpy.spin(server_node)

    except KeyboardInterrupt:
        print("Terminating Node...")

    finally:
        server_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

