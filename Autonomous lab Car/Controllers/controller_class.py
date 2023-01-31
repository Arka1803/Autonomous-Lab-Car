#!/usr/bin/env python3
import rospy
import math
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from geometry_msgs.msg import PoseWithCovarianceStamped
from geometry_msgs.msg import PointStamped
import message_filters


def remap( x, oMin, oMax, nMin, nMax ):

    #range check
    if oMin == oMax:
        print ('Warning: Zero input range')
        return None

    if nMin == nMax:
        print ('Warning: Zero output range')
        return None

    #check reversed input range
    reverseInput = False
    oldMin = min( oMin, oMax )
    oldMax = max( oMin, oMax )
    if not oldMin == oMin:
        reverseInput = True

    #check reversed output range
    reverseOutput = False   
    newMin = min( nMin, nMax )
    newMax = max( nMin, nMax )
    if not newMin == nMin :
        reverseOutput = True

    portion = (x-oldMin)*(newMax-newMin)/(oldMax-oldMin)
    if reverseInput:
        portion = (oldMax-x)*(newMax-newMin)/(oldMax-oldMin)

    result = portion + newMin
    if reverseOutput:
        result = newMax - portion

    return result



def read_car_pose_callback(data):

    x_axis_pose = data.pose.position.x
    y_axis_pose = data.pose.position.y
    yaw_value = data.pose.orientation.z
    yaw_angle_degrees =remap(yaw_value, -1,+1,-180,+180)
    yaw_angle_radian = yaw_angle_degrees*(math.pi/180) 
 

       
def clicked_point_callback(data):
    
    x_axis = data.point.x
    y_axis = data.point.y

    






if __name__ == '__main__':

    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("clicked_point",PointStamped, clicked_point_callback)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback)
   
    rospy.spin()
    
 
    
