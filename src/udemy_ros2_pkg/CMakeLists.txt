
cmake_minimum_required(VERSION 3.8)
project(udemy_ros2_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
    add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(action_msgs REQUIRED)

# Generate custom ROS 2 services and actions
rosidl_generate_interfaces(${PROJECT_NAME}
    "srv/OddEvenCheck.srv"
    "srv/TurnCamera.srv"
    "action/Navigate.action"
    DEPENDENCIES
        sensor_msgs
        geometry_msgs
        action_msgs
)

# Install Python scripts
install(
    PROGRAMS
        script/publisher.py
        script/subscriber.py
        script/rpm_pub.py
        script/speed_calc.py
        script/service_server.py
        script/service_client.py
        script/turn_camera_server.py
        script/turn_camera_client.py
        script/action_server.py
        script/action_client.py
        script/robot_position.py
        script/lidar_subscriber.py
    DESTINATION lib/${PROJECT_NAME}
)

# Install OpenCV images
install(
    DIRECTORY opencv_images
    DESTINATION share/${PROJECT_NAME}
)

# Install launch, worlds and models
install(
    DIRECTORY launch worlds models
    DESTINATION share/${PROJECT_NAME}
)

# Export interface dependencies
ament_export_dependencies(rosidl_default_runtime)

if(BUILD_TESTING)
    find_package(ament_lint_auto REQUIRED)
    set(ament_cmake_copyright_FOUND TRUE)
    set(ament_cmake_cpplint_FOUND TRUE)
    ament_lint_auto_find_test_dependencies()
endif()

ament_package()
