from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource, AnyLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    slam_toolbox_dir = get_package_share_directory('slam_toolbox')
    sllidar_dir = get_package_share_directory('sllidar_ros2')
    foxglove_dir = get_package_share_directory('foxglove_bridge')

    slam_params = os.path.join(
        os.path.expanduser('~'),
        'autonomous-mini-car', 'ros2_ws', 'mapper_params_online_async.yaml'
    )

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(sllidar_dir, 'launch', 'sllidar_a1_launch.py')
            )
        ),
        Node(
            package='minicar_perception',
            executable='laser_tf_broadcaster',
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(slam_toolbox_dir, 'launch', 'online_async_launch.py')
            ),
            launch_arguments={
                'slam_params_file': slam_params,
                'use_sim_time': 'false'
            }.items()
        ),
        IncludeLaunchDescription(
            AnyLaunchDescriptionSource(
                os.path.join(foxglove_dir, 'launch', 'foxglove_bridge_launch.xml')
            )
        ),
    ])