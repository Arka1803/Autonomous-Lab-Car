#!/usr/bin/env python3
import rospy
import math
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from geometry_msgs.msg import PoseWithCovarianceStamped
from geometry_msgs.msg import PointStamped
from sensor_msgs.msg import Imu

#LQR Controller
#States need to be considered: x,y,yaw

#Global Vehicle States measured directly from sensor 
global lin_accel_x
global lin_accel_y
global lin_accel_z
global ang_vel_x
global ang_vel_y
global ang_vel_z

#Vehicle states estimated
global x_axis_pose
global y_axis_pose
global yaw_angle_radian

#Calculated from estimated states
global Velocity

#Global Coordinates 
global x_axis
global y_axis


#Initialize States
lin_accel_x= 0.0
lin_accel_y = 0.0
lin_accel_z = 0.0
ang_vel_x= 0.0
ang_vel_y =0.0
ang_vel_z =0.0
x_axis_pose=0.0
y_axis_pose=0.0
yaw_angle_radian =0.0

Velocity = 0.0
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
    global lin_vel_x
    global lin_vel_y
     
    x_axis_pose_prev = x_axis_pose
    y_axis_pose_prev = y_axis_pose
    x_axis_pose = data.pose.position.x
    y_axis_pose = data.pose.position.y

    #Velocity Estimation(Time instance is 0.1s)

    #dist = math.sqrt(math.pow((x_axis_pose_prev - x_axis_pose),2),math.pow((y_axis_pose_prev-y_axis_pose),2))
    lin_vel_x = (x_axis_pose- x_axis_pose_prev)
    lin_vel_y = (y_axis_pose - y_axis_pose_prev)
    
    yaw_value = data.pose.orientation.z
    yaw_angle_degrees =remap(yaw_value, -1,+1,-180,+180)
    yaw_angle_radian = yaw_angle_degrees*(math.pi/180) 
    rospy.loginfo(lin_vel_x)
    #rospy.loginfo(lin_vel_y)

           
def read_clicked_point_callback(data):
 
    global x_axis
    global y_axis
    x_axis = data.point.x
    y_axis = data.point.y
       

def read_camera_imu(data):


    lin_accel_x = data.linear_acceleration.x
    lin_accel_y = data.linear_acceleration.y
    lin_accel_z = data.linear_acceleration.z


    ang_vel_x = data.angular_velocity.x
    ang_vel_y = data.angular_velocity.y
    ang_vel_z = data.angular_velocity.z
    #rospy.loginfo(lin_accel_x)



if __name__ == '__main__':

    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback, queue_size= 10)
    rospy.Subscriber("clicked_point",PointStamped, read_clicked_point_callback, queue_size= 10)
    rospy.Subscriber("camera/imu",Imu, read_camera_imu)


    rate = rospy.Rate(10)
    while not rospy.is_shutdown():

        # Write loop code
        rate.sleep()
    
 
    
