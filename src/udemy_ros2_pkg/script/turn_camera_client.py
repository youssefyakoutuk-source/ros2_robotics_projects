#!/usr/bin/env python3

import cv2
import rclpy

from rclpy.node import Node
from udemy_ros2_pkg.srv import TurnCamera
from cv_bridge import CvBridge


class TurnCameraClient(Node):

    def __init__(self):
        super().__init__('turn_camera_client_node')

        self.client = self.create_client(
            TurnCamera,
            'turn_camera'
        )

        self.bridge = CvBridge()

    def send_request(self, num):

        req = TurnCamera.Request()
        req.degree_turn = float(num)

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

        self.get_logger().info(
            f'Sending camera rotation request: {num} degrees'
        )

        future = self.client.call_async(req)

        rclpy.spin_until_future_complete(self, future)

        return future.result()

    def display_image(self, image_msg):

        image = self.bridge.imgmsg_to_cv2(
            image_msg,
            desired_encoding='bgr8'
        )

        cv2.imshow("Turn Camera Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


def main(args=None):

    rclpy.init(args=args)

    client_node = TurnCameraClient()

    print("Turn Camera Client Node Running...")

    try:

        user_input = input(
            "Enter a number in degrees to turn the camera: "
        )

        res = client_node.send_request(user_input)

        if res is not None:
            client_node.display_image(res.image)
        else:
            client_node.get_logger().error(
                "Service returned no response."
            )

    except ValueError:
        print("Please enter a valid number.")

    except KeyboardInterrupt:
        print("Terminating Node...")

    finally:
        client_node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
