#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from udemy_ros2_pkg.action import Navigate


class NavigateActionClient(Node):

    def __init__(self):
        super().__init__('navigate_action_client_node')

        self._action_client = ActionClient(
            self,
            Navigate,
            'navigate'
        )

        self.get_logger().info('Navigate Action Client Running...')

    def send_goal(self, x, y, z):

        goal_msg = Navigate.Goal()

        goal_msg.goal_point.x = float(x)
        goal_msg.goal_point.y = float(y)
        goal_msg.goal_point.z = float(z)

        self.get_logger().info('Waiting for action server...')

        self._action_client.wait_for_server()

        self.get_logger().info('Sending navigation goal...')

        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )

        self._send_goal_future.add_done_callback(
            self.goal_response_callback
        )

    def feedback_callback(self, feedback_msg):

        feedback = feedback_msg.feedback

        self.get_logger().info(
            f'Distance remaining: {feedback.distance_to_point:.3f} m'
        )

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            return

        self.get_logger().info('Goal Accepted')

        self._get_result_future = goal_handle.get_result_async()

        self._get_result_future.add_done_callback(
            self.get_result_callback
        )

    def get_result_callback(self, future):

        result = future.result().result

        self.get_logger().info(
            f'Navigation completed! Elapsed time: '
            f'{result.elapsed_time:.2f} seconds'
        )

        rclpy.shutdown()


def main(args=None):

    rclpy.init(args=args)

    action_client_node = NavigateActionClient()

    try:

        x = float(input('Enter an X coordinate: '))
        y = float(input('Enter a Y coordinate: '))
        z = float(input('Enter a Z coordinate: '))

        action_client_node.send_goal(x, y, z)

        rclpy.spin(action_client_node)

    except ValueError:
        print('Please enter valid numbers.')

    except KeyboardInterrupt:
        pass

    finally:

        action_client_node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
