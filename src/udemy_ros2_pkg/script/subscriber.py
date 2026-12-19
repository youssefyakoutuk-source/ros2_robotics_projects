#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class HelloWorldSubscriber(Node):

    def __init__(self):
        super().__init__('hello_world_sub_node')

        self.subscriber_ = self.create_subscription(
            String,
            'hello_world',
            self.subscriber_callback,
            10
        )

    def subscriber_callback(self, msg):
        self.get_logger().info(
            'Received: "%s"' % msg.data
        )


def main(args=None):

    rclpy.init(args=args)

    my_sub = HelloWorldSubscriber()

    print("New Subscriber Node Running...")

    try:
        rclpy.spin(my_sub)

    except KeyboardInterrupt:
        print("Terminating Subscriber Node...")

    finally:
        my_sub.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
