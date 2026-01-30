"""
Launch file to display robot in Rviz
and control different joints with joint state publisher gui
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    ld = LaunchDescription()

    rviz_config_dir = os.path.join(
        get_package_share_directory("h1_description"), "config", "display.rviz"
    )

    urdf_file_name = "h1_2.urdf"

    urdf = os.path.join(
        get_package_share_directory("ros_gz_h1_description"),
        "models",
        "h1_ign",
        urdf_file_name,
    )

    rviz_node = Node(
        package="rviz2",
        exec_name="rviz2",
        executable="rviz2",
        arguments=["-d", rviz_config_dir],
        output="screen",
    )

    robot_state_pub_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        exec_name="robot_state_publisher",
        output="screen",
        arguments=[urdf],
    )

    joint_state_pub_node = Node(
        package="joint_state_publisher",
        executable="joint_state_publisher",
        exec_name="joint_state_publisher",
        output="screen",
        arguments=[urdf],
    )

    joint_state_pub_gui_node = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        exec_name="joint_state_publisher_gui",
        output="screen",
        arguments=[urdf],
    )

    ld.add_action(joint_state_pub_node)
    ld.add_action(joint_state_pub_gui_node)
    ld.add_action(rviz_node)
    ld.add_action(robot_state_pub_node)

    return ld
