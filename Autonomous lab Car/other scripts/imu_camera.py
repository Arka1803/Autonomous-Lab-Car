#!/usr/bin/env python

import rospy
from geometry_msgs.msg import PoseStamped
from sensor_msgs.msg import Imu
import matplotlib.pyplot as plt 
#Required Position

xref = 2.0
yref = 2.0
K=0.5
coordinates=[[], []]

def get_accel(msg):

    x_lin_accel= msg.linear_accleration.x

  
    rospy.loginfo("(%s)\n", x_lin_accel)


if __name__ == '__main__':
    rospy.init_node('Read_Pose', anonymous=False)
    rospy.Subscriber("/camera/accel/sample", Imu, get_accel)
    rospy.spin()
  

    



    



   



    


