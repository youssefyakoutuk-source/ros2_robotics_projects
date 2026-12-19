#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

WHEEL_RADIUS_DEFAULT = 12.5 / 100  # Convert cm to metres


class SpeedCalculator(Node):

    def __init__(self):
        super().__init__('speed_calc_node')

        # Declare wheel radius parameter
        self.declare_parameter(
            "wheel_radius",
            WHEEL_RADIUS_DEFAULT
        )

        # Get wheel radius parameter
        self.wheel_radius = self.get_parameter(
            "wheel_radius"
        ).value

        print(f"Wheel radius: {self.wheel_radius} m")

        # Subscribe to RPM
        self.subscriber_ = self.create_subscription(
            Float32,
            '/rpm',
            self.calculate_speed,
            10
        )

        # Publish calculated speed
        self.pub = self.create_publisher(
            Float32,
            '/speed',
            10
        )

    def calculate_speed(self, rpm_msg):

        # Calculate linear speed in m/s
        speed = (
            rpm_msg.data * self.wheel_radius * 2 * 3.14159 / 60
        )

        speed_msg = Float32()
        speed_msg.data = float(speed)

        self.pub.publish(speed_msg)

        self.get_logger().info(
            f'RPM: {rpm_msg.data:.2f}, Speed: {speed:.3f} m/s'
        )


def main(args=None):

    rclpy.init(args=args)

    my_sub = SpeedCalculator()

    print("Speed Calculator Node Running...")

    try:
        rclpy.spin(my_sub)

    except KeyboardInterrupt:
        print("Terminating Speed Calculator Node...")

    finally:
        my_sub.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
