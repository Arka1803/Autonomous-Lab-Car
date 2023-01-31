#!/usr/bin/env python3
import math
import rospy

from std_msgs.msg import Float64
from geometry_msgs.msg import PointStamped
from visualization_msgs.msg import Marker



global x_axis
global y_axis

x_axis = 0
y_axis = 0

coordinate_x = []
coordinate_y = []

def read_clicked_point_callback(data):
 
    x_axis = data.point.x
    y_axis = data.point.y
    coordinate_x.append(x_axis)
    coordinate_y.append(y_axis)

   
    

def output():
    print(coordinate_x, coordinate_y)



if __name__ == '__main__':

   
    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("clicked_point",PointStamped, read_clicked_point_callback)



    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        
        output() 
        rate.sleep()


