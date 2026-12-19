
from setuptools import find_packages, setup

package_name = 'udemy_ros2_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='youssf',
    maintainer_email='youssf@todo.todo',
    description='ROS 2 Python publisher package',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher = udemy_ros2_pkg.publisher:main',
            'subscriber = udemy_ros2_pkg.subscriber:main',
            'service_server = udemy_ros2_pkg.service_server:main',
        ],
    },
)
