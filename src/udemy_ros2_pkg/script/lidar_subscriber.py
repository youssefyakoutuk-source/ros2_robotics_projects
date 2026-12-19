
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2


class LidarSubscriber(Node):

    def __init__(self):
        super().__init__('lidar_subscriber_node')

        self.subscription = self.create_subscription(
            PointCloud2,
            '/lidar_points',
            self.lidar_callback,
            10
        )

        self.get_logger().info('LiDAR Subscriber Started')

    def lidar_callback(self, msg):

        self.get_logger().info(
            f'Received {msg.width} LiDAR points'
        )

        points = point_cloud2.read_points(
            msg,
            field_names=('x', 'y', 'z'),
            skip_nans=True
        )

        for i, point in enumerate(points[:5]):
            self.get_logger().info(
                f'Point {i + 1}: X={point[0]:.3f}, '
                f'Y={point[1]:.3f}, Z={point[2]:.3f}'
            )


def main(args=None):

    rclpy.init(args=args)

    node = LidarSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
