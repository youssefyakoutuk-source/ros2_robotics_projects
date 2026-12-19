#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from udemy_ros2_pkg.srv import OddEvenCheck


class OddEvenCheckClient(Node):

    def __init__(self):
        super().__init__('odd_even_client_node')

        self.client = self.create_client(
            OddEvenCheck,
            'odd_even_check'
        )

        self.req = OddEvenCheck.Request()

    def send_request(self, num):

        self.req.number = int(num)

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

        self.future = self.client.call_async(self.req)

        rclpy.spin_until_future_complete(self, self.future)

        self.result = self.future.result()

        return self.result


def main(args=None):

    rclpy.init(args=args)

    client_node = OddEvenCheckClient()

    print("Odd Even Check Client Running...")

    try:
        user_input = input("Enter an integer: ")

        res = client_node.send_request(user_input)

        print("Server returned: " + res.decision)

    except ValueError:
        print("Please enter a valid integer.")

    except KeyboardInterrupt:
        print("Terminating Node...")

    finally:
        client_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
