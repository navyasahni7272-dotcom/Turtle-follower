import rclpy
import math
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
turtle1_pose = None
turtle2_pose = None
def turtle1_callback(msg):
    global turtle1_pose
    turtle1_pose = msg
def turtle2_callback(msg):
    global turtle2_pose
    turtle2_pose = msg
def main(args=None):
    global turtle1_pose, turtle2_pose
    rclpy.init(args=args)
    node = Node('turtle_follower')
    sub1 = node.create_subscription(
        Pose,
        '/turtle1/pose',
        turtle1_callback,
        10
    )
    sub2 = node.create_subscription(
        Pose,
        '/turtle2/pose',
        turtle2_callback,
        10
    )
    publisher = node.create_publisher(
        Twist,
        '/turtle2/cmd_vel',
        10
    )
    def follow_turtle():
        x1 = turtle1_pose.x
        y1 = turtle1_pose.y
        x2 = turtle2_pose.x
        y2 = turtle2_pose.y
        distance = math.sqrt(
            (x1 - x2)**2 + (y1 - y2)**2
        )
        angle = math.atan2(y1 - y2, x1 - x2)
        angle_diff = angle - turtle2_pose.theta
        msg = Twist()
        publisher.publish(msg)
    timer = node.create_timer(0.05, follow_turtle)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    main()
