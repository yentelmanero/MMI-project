from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        
        # Handler node
        Node(
            package='MMI_Project_Package',
            executable='handler',
            name='handler_node',
            output='screen'
        ),

        # # LED control node
        Node(
            package='MMI_Project_Package',
            executable='led',
            name='led_node',
            output='screen'
        ),

        # Camera + gesture detector
        Node(
            package='MMI_Project_Package',
            executable='camera',
            name='camera_node',
            output='screen'
        ),

        # Spring/motor latch controller
        Node(
            package='MMI_Project_Package',
            executable='motor',
            name='motor_node',
            output='screen'
        ),

        # Button node
        Node(
            package='MMI_Project_Package',
            executable='button',
            name='button_node',
            output='screen'
        ),

    ])
