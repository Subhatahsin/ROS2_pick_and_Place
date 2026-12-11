"""Starts both nodes with one command.

    ros2 launch gripper_listener pick_place.launch.py video_path:=/home/saba/hand.mp4
    ros2 launch gripper_listener pick_place.launch.py source:=webcam
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('source', default_value='video'),
        DeclareLaunchArgument('video_path', default_value=''),
        DeclareLaunchArgument('show_window', default_value='false'),

        Node(
            package='hand_detector',
            executable='hand_detector',
            output='screen',
            parameters=[{
                'source': LaunchConfiguration('source'),
                'video_path': LaunchConfiguration('video_path'),
                'show_window': LaunchConfiguration('show_window'),
            }],
        ),
        Node(
            package='gripper_listener',
            executable='gripper_listener',
            output='screen',
        ),
    ])
