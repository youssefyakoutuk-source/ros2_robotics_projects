from launch import LaunchDescription
from launch.actions import ExecuteProcess, SetEnvironmentVariable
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
        "wheeled_model_world.sdf"
    )

    simulation_models_path = Path(
        udemy_ros2_pkg_path,
        "models"
    )

    # Set Gazebo Classic model path
    set_gazebo_model_path = SetEnvironmentVariable(
        name="GAZEBO_MODEL_PATH",
        value=str(simulation_models_path)
    )

    # Start Gazebo Classic
    gazebo = ExecuteProcess(
        cmd=[
            "gazebo",
            "--verbose",
            "-s", "libgazebo_ros_init.so",
            "-s", "libgazebo_ros_factory.so",
            str(simulation_world_file_path)
        ],
        output="screen"
    )

    return LaunchDescription([
        set_gazebo_model_path,
        gazebo
    ])