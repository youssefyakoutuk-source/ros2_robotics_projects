#!/usr/bin/env python3

import math
import time

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, GoalResponse, CancelResponse

from geometry_msgs.msg import Point
from udemy_ros2_pkg.action import Navigate


DISTANCE_THRESHOLD = 0.125


class NavigateActionServer(Node):

    def __init__(self):
        super().__init__('navigate_action_server_node')

        self.robot_current_position = None

        self.sub = self.create_subscription(
            Point,
            '/robot_position',
            self.update_robot_position,
            10
        )

        self._action_server = ActionServer(
            self,
            Navigate,
            'navigate',
            execute_callback=self.navigate_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback
        )

        self.get_logger().info('Navigate Action Server Running...')

    def goal_callback(self, goal_request):
        self.get_logger().info('Received navigation goal')
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Cancellation requested')
        return CancelResponse.ACCEPT

    def update_robot_position(self, msg):

        self.robot_current_position = [
            msg.x,
            msg.y,
            msg.z
        ]

    def navigate_callback(self, goal_handle):

        self.get_logger().info('Executing navigation goal...')

        start_time = time.monotonic()

        goal = goal_handle.request.goal_point

        robot_goal_point = [
            goal.x,
            goal.y,
            goal.z
        ]

        feedback_msg = Navigate.Feedback()

        while True:

            if goal_handle.is_cancel_requested:
                goal_handle.canceled()

                result = Navigate.Result()
                result.elapsed_time = float(
                    time.monotonic() - start_time
                )

                return result

            if self.robot_current_position is None:
                self.get_logger().info(
                    'Waiting for robot position...'
                )
                time.sleep(0.1)
                continue

            distance_to_goal = math.dist(
                self.robot_current_position,
                robot_goal_point
            )

            if distance_to_goal <= DISTANCE_THRESHOLD:
                break

            feedback_msg.distance_to_point = float(
                distance_to_goal
            )

            goal_handle.publish_feedback(feedback_msg)

            self.get_logger().info(
                f'Distance remaining: {distance_to_goal:.3f} m'
            )

            time.sleep(0.1)

        goal_handle.succeed()

        result = Navigate.Result()

        result.elapsed_time = float(
            time.monotonic() - start_time
        )

        self.get_logger().info(
            f'Goal reached! Time: {result.elapsed_time:.2f} seconds'
        )

        return result


def main(args=None):

    rclpy.init(args=args)

    node = NavigateActionServer()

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
