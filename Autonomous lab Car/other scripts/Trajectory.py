#!/usr/bin/env python

import rospy
from geometry_msgs.msg import PoseStamped
import matplotlib.pyplot as plt 
#Required Position

xref = 2.0
yref = 2.0
K=0.5
coordinates=[[], []]

def save_data(msg):
   
   # Vehicle States
    yaw =msg.pose.orientation.z
    x=msg.pose.position.x
    y=msg.pose.position.y

    coordinates[0].append(x)
    coordinates[1].append(y)
  
    rospy.loginfo("(%s, %s)\n", coordinates[0][-1], coordinates[1][-1])


if __name__ == '__main__':
    rospy.init_node('Read_Pose', anonymous=False)
    rospy.Subscriber("slam_out_pose", PoseStamped, save_data)
    rospy.spin()
    plt.plot([0, 1], [0, 0], '-r')
    plt.plot(coordinates[0], coordinates[1])
    plt.axis([-1, 1, -1, 1])
    plt.show()

    



    


