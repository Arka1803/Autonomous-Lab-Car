#!/usr/bin/env python

import rospy
from geometry_msgs.msg import PoseStamped
import matplotlib.pyplot as plt 
#Required Position

xref = 2.0
yref = 2.0
K=0.5
x_ma = []
y_ma =[]
yaw_ma=[]
coordinates=[[], []]


window_size=100

def save_data(msg):
    
    global x_ma
    global y_ma
    global yaw_ma
   # Vehicle States
    yaw =msg.pose.orientation.z
    x=msg.pose.position.x
    y=msg.pose.position.y

    x_ma.append(x)
    y_ma.append(y)
  

    if len(x_ma) > window_size & len(y_ma)>window_size:
        x_ma = x_ma[-window_size:]
        y_ma = y_ma[-window_size:]
 
    
    
    
    X_MOVING_AVERAGE= sum(x_ma) / window_size
    Y_MOVING_AVERAGE= sum(y_ma) / window_size

    coordinates[0].append(X_MOVING_AVERAGE)
    coordinates[1].append(Y_MOVING_AVERAGE)
    rospy.loginfo("(%s, %s)\n", X_MOVING_AVERAGE , Y_MOVING_AVERAGE)
    


if __name__ == '__main__':
    
    rospy.init_node('Read_Pose', anonymous=False)
    rospy.Subscriber("slam_out_pose", PoseStamped, save_data)
    rospy.spin()
    plt.plot([0, 1], [0, 0], '-r')
    plt.plot(coordinates[0], coordinates[1])
    plt.axis([-1, 1, -1, 1])
    plt.show()

    



    


