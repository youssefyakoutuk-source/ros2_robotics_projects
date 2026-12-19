
from launch import LaunchDescription

from launch.actions import (
    ExecuteProcess,
    SetEnvironmentVariable,
    RegisterEventHandler,
    EmitEvent
)

from launch.event_handlers import OnProcessExit
from launch.events import Shutdown

from launch_ros.actions import Node

from ament_index_python.packages import get_package_share_directory

from pathlib import Path


def generate_launch_description():

    # Get package path
    udemy_ros2_pkg_path = get_package_share_directory(
        "udemy_ros2_pkg"
    )

    # World and models paths
    simulation_world_file_path = Path(
        udemy_ros2_pkg_path,
        "worlds",
        "simulation_project_world.sdf"
    )

    simulation_models_path = Path(
        udemy_ros2_pkg_path,
        "models"
    )

    # Set Ignition Gazebo resource path
    set_ignition_resource_path = SetEnvironmentVariable(
        name="IGN_GAZEBO_RESOURCE_PATH",
        value=str(simulation_models_path)
    )

    # Start Ignition Gazebo 6
    simulation = ExecuteProcess(
     cmd=[
    "ign",
    "gazebo",
    "-s",
    "-r",
    "-v", "4",
    str(simulation_world_file_path)
],
        output="screen"
    )

    # ROS 2 - Ignition Gazebo bridge
    bridge = Node(
        package="ros_ign_bridge",
        executable="parameter_bridge",
        arguments=[
            "/cmd_vel@geometry_msgs/msg/Twist]ignition.msgs.Twist",
            "/camera@sensor_msgs/msg/Image[ignition.msgs.Image",
            "/camera_rod_pos@std_msgs/msg/Float64@ignition.msgs.Double"
        ],
       remappings=[
            ("/camera", "/camera/image_raw")
        ],
        output="screen"
    )

    # Shutdown launch when simulation exits
    shutdown_event = RegisterEventHandler(
        OnProcessExit(
            target_action=simulation,
            on_exit=[
                EmitEvent(event=Shutdown())
            ]
        )
    )

    return LaunchDescription([
        set_ignition_resource_path,
        simulation,
        bridge,
        shutdown_event
    ])
