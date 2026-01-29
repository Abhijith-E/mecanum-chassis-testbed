#!/usr/bin/python3
# coding=utf8

import sys
import rospy
from chassis_control.msg import *

# Check Python version (must be Python 3)
if sys.version_info.major == 2:
    print('Please run this program with python3!')
    sys.exit(0)

# Program description
print('''
**********************************************************
************ Function: Car Forward/Backward/Left/Right Demo ************
**********************************************************
----------------------------------------------------------
Official website: https://www.hiwonder.com
Online mall: https://hiwonder.tmall.com
----------------------------------------------------------
Tips:
 * Press Ctrl+C to stop the program. If it fails, try multiple times!
----------------------------------------------------------
''')

start = True

# Shutdown handler (executed before node stops)
def stop():
    global start
    start = False
    print('Shutting down...')
    # Publish zero velocity to stop the chassis
    set_velocity.publish(0, 0, 0)

if __name__ == '__main__':
    # Initialize ROS node
    rospy.init_node('car_move_demo', log_level=rospy.DEBUG)

    # Register shutdown callback
    rospy.on_shutdown(stop)

    # Mecanum wheel chassis velocity control publisher
    set_velocity = rospy.Publisher(
        '/chassis_control/set_velocity',
        SetVelocity,
        queue_size=1
    )

    while start:
        # Publish velocity command:
        # Linear speed = 60
        # Direction angle = 90 degrees
        # Yaw angular velocity = 0 (negative value means clockwise)
        set_velocity.publish(60, 90, 0)   # Move forward
        rospy.sleep(2)                    # Delay for 2 seconds

        set_velocity.publish(60, 0, 0)    # Move right
        rospy.sleep(2)                    # Delay for 2 seconds

        set_velocity.publish(60, 270, 0)  # Move backward
        rospy.sleep(2)                    # Delay for 2 seconds

        set_velocity.publish(60, 180, 0)  # Move left
        rospy.sleep(2)

    # Stop the chassis when exiting loop
    set_velocity.publish(0, 0, 0)
    print('Program terminated')
