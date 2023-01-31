#!/usr/bin/env python3
import rospy
import math
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from geometry_msgs.msg import PoseWithCovarianceStamped
from geometry_msgs.msg import PointStamped
from sensor_msgs.msg import LaserScan

#Global state Variables

global yaw_value
global Velocity 
#Initialize States

Velocity=1

#clicked_points 
yaw_value =0
global cmd_vel
cmd_vel = 0

pub_vel= rospy.Publisher('commands/motor/speed',Float64, queue_size=10)
pub_steer = rospy.Publisher('commands/servo/position',Float64,queue_size=10)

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
  
    global yaw_value
    yaw_value = data.pose.orientation.z
   

def yaw_rate_control():

    yaw_ref = 0
    global yaw_value
    global Velocity
    P = 8
    error = yaw_ref-yaw_value
    steering_angle = -P*error
    steering_angle_remapped = remap(steering_angle,-1,1,0,1 )
    #rospy.loginfo(steering_angle_remapped)
    return steering_angle_remapped

    
 
def publish_vesc_commands():

    #cmd_vel= 1500*Velocity
    steering = yaw_rate_control()
    pub_steer.publish(steering)
    #rospy.loginfo(cmd_vel)
    #pub_vel.publish(cmd_vel)


def ob_avoidance(msg):

    threshhold = 1
    data = list(msg.ranges[84:230])
    min_value = min(data)
    rospy.loginfo(min_value)

    if min_value < threshhold:
	

       cmd_vel = 0*Velocity

    else:
       cmd_vel = 2000* Velocity

    rospy.loginfo(cmd_vel)

    #for i in range(len(data)):

        #if data[i] < threshhold:

         #   cmd_vel = 0
        #else:
         #   cmd_vel = 2500*Velocity

    #rospy.loginfo(cmd_vel)
    pub_vel.publish(cmd_vel)





if __name__ == '__main__':

    rospy.init_node('yaw_rate_control',anonymous=True)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback)
    rospy.Subscriber("scan", LaserScan, ob_avoidance)

    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        publish_vesc_commands()
        rate.sleep()
