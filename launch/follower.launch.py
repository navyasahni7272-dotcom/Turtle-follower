from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtle_follower',
            executable='follower',
            name='turtle_follower',
            output='screen'
        )
    ])
    
