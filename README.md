# Turtle Follower

A ROS 2 Humble project built using Python, where Turtle 2 autonomously follows Turtle 1 in the turtlesim simulation.

## How It Works

- Subscribes to the pose of Turtle 1 and Turtle 2.
- Calculates the distance and angle between the turtles.
- Publishes velocity commands to control Turtle 2.
- Uses ROS 2 topics, subscribers, and publishers for communication.

## Technologies Used

- ROS 2 Humble
- Python
- turtlesim
- geometry_msgs
- rclpy
