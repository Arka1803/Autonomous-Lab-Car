#!/usr/bin/env python3
import rospy
import math
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from geometry_msgs.msg import PoseWithCovarianceStamped
from geometry_msgs.msg import PointStamped


#Global state Variables

global x_axis_pose
global y_axis_pose
global yaw_angle_radian
global x_axis
global y_axis
global Velocity 
global rear_x_axis_pose
global rear_y_axis_pose

#Initialize States
x_axis_pose=0.0
y_axis_pose=0.0
yaw_angle_radian =0.0
rear_x_axis_pose =0.0
rear_y_axis_pose= 0.0
Velocity=1
#clicked_points 
x_axis=0.0
y_axis=0.0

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

    global x_axis_pose
    global y_axis_pose
    global yaw_angle_radian


    x_axis_pose = data.pose.position.x
    y_axis_pose = data.pose.position.y
    yaw_value = data.pose.orientation.z
    yaw_angle_degrees =remap(yaw_value, -1,+1,-180,+180)
    yaw_angle_radian = yaw_angle_degrees*(math.pi/180) 
           
def read_clicked_point_callback(data):
 
    global x_axis
    global y_axis
    x_axis = data.point.x
    y_axis = data.point.y
       

def compute_steering_angle():

    global x_axis_pose
    global y_axis_pose
    global yaw_angle_radian
    global Velocity
    global x_axis       #clicked_point x
    global y_axis       #clicked_point_y
    global rear_x_axis_pose
    global rear_y_axis_pose
    WB = 0.26
    Lf = 1
    rear_x_axis_pose = x_axis_pose - ((WB/2)*math.cos(yaw_angle_radian))
    rear_y_axis_pose = y_axis_pose - ((WB/2)*math.sin(yaw_angle_radian))
    hypten= math.sqrt(math.pow((x_axis-x_axis_pose),2),math.pow((y_axis-y_axis_pose),2))


    alpha = math.atan2(y_axis-rear_y_axis_pose,x_axis-rear_x_axis_pose)-yaw_angle_radian
    delta = math.atan2((2*WB*math.sin(alpha)/Lf),1)
    delta_degrees= (delta*180)/math.pi
    delta_remapped = remap(delta_degrees,-30,+30,0,+1)
    return delta_remapped
    #rospy.loginfo(delta_degrees)
    #rospy.loginfo(delta_remapped)


def publish_vesc_commands():

    cmd_vel= 1500
    steering_angle = compute_steering_angle()
    pub_steer.publish(steering_angle)
    pub_vel.publish(cmd_vel)





if __name__ == '__main__':

    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback)
    rospy.Subscriber("clicked_point",PointStamped, read_clicked_point_callback)


    rate = rospy.Rate(10)
    while not rospy.is_shutdown():
        publish_vesc_commands()
        rate.sleep()
    
 
    
