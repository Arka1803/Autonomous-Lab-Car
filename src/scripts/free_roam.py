#!/usr/bin/env python
import rospy
from std_msgs.msg import Int32
from geometry_msgs.msg import Vector3
from time import sleep 
# throttle = 1540
# steer = 90

def send_data(steering_angle):
    rospy.loginfo("received : %s", steering_angle)
    data = Vector3()
    if steering_angle.data == -1:
        data.x = 1440
        data.y = 90
    else:
        data.x = 1540
        data.y = steering_angle.data
    
    pub = rospy.Publisher('/motion', Vector3, queue_size=10)
    pub.publish(data) 



# def listener():
#     timer = rospy.Timer(rospy.Duration(0.5), timer_callback)
#     timer.shutdown()

if __name__ == '__main__':
    rospy.init_node('motion_node', anonymous=False)
    rospy.Subscriber("ob_detection", Int32, send_data)
    rospy.spin()
