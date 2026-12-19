#!/usr/bin/env python3

import math
import rclpy

from rclpy.node import Node
from geometry_msgs.msg import Point


class RobotPosition(Node):

    def __init__(self):
        super().__init__('robot_position_node')

        self.publisher = self.create_publisher(
            Point,
            '/robot_position',
            10
        )

        self.current_position = [0.0, 0.0, 0.0]
        self.goal_position = [2.0, 3.0, 0.0]

        self.speed = 0.5

        self.timer = self.create_timer(0.1, self.publish_position)

        self.get_logger().info('Robot Position Publisher Running...')

    def publish_position(self):

        distance = math.dist(
            self.current_position,
            self.goal_position
        )

        if distance > 0.01:

            step = min(self.speed * 0.1, distance)
            ratio = step / distance

            for i in range(3):
                self.current_position[i] += (
                    self.goal_position[i] - self.current_position[i]
                ) * ratio

        msg = Point()
        msg.x = self.current_position[0]
        msg.y = self.current_position[1]
        msg.z = self.current_position[2]

        self.publisher.publish(msg)

        self.get_logger().info(
            f'Robot position: X={msg.x:.3f}, Y={msg.y:.3f}, Z={msg.z:.3f}'
        )


def main(args=None):

    rclpy.init(args=args)
    node = RobotPosition()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
