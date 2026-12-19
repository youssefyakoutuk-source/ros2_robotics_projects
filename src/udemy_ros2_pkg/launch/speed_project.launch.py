
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    rpm_publisher = Node(
        package='udemy_ros2_pkg',
        executable='rpm_pub.py',
        name='rpm_pub_node',
        output='screen'
    )

    speed_calculator = Node(
        package='udemy_ros2_pkg',
        executable='speed_calc.py',
        name='speed_calc_node',
        parameters=[{
            "wheel_radius": 0.5
        }],
        output='screen'
    )

    return LaunchDescription([
        rpm_publisher,
        speed_calculator
    ])
