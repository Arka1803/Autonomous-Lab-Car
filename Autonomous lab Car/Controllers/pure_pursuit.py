#!/usr/bin/env python3
import math
import rospy
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from geometry_msgs.msg import PointStamped



#Declaration of Publishers
pub_vel= rospy.Publisher('commands/motor/speed',Float64, queue_size=10)
pub_steer = rospy.Publisher('commands/servo/position',Float64,queue_size=10)


global x_axis_pose
global y_axis_pose
global yaw_angle_radian
global x_axis
global y_axis
global Velocity 
global rear_x_axis_pose
global rear_y_axis_pose
global MIN_DIST
global WB
global Lf
global x_idx
global y_idx
coordinate_x = []
coordinate_y = []
x_idx =0
y_idx=0

#Initialize States
x_axis_pose = 0.0
y_axis_pose = 0.0
yaw_angle_radian = 0.0
Velocity = 0.0
#clicked_points 
x_axis = 0.0
y_axis = 0.0
MIN_DIST = 0.8
WB = 0.26
Lf = 1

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
    coordinate_x.append(x_axis)
    coordinate_y.append(y_axis)



#helper functions
def dist(x1, y1, x2, y2):
    
    l = math.sqrt(math.pow((x1-x2),2) + math.pow((y1-y2),2))
    #rospy.loginfo(l)
    return l



#angle calculation
def calc_angle():

    global x_idx
    global y_idx
    #update target point
    if len(coordinate_x) & len(coordinate_y) == 0:
        return

    if(dist(x_axis_pose, y_axis_pose, coordinate_x[x_idx], coordinate_y[y_idx]) <= MIN_DIST):
        #rospy.loginfo(x_idx)
        x_idx= x_idx+ 1
        y_idx=y_idx+ 1

    #hypotenuse = dist(cur_pos.x, cur_pos.y, pt.x, pt.y)
    yaw = yaw_angle_radian
    rear_x = x_axis_pose - ((WB/2)*math.cos(yaw))
    rear_y = y_axis_pose - ((WB/2)*math.sin(yaw))
    alpha = math.atan2(coordinate_y[y_idx]- rear_y, coordinate_x[x_idx] - rear_x)
    delta = math.atan2((2 * WB * math.sin(alpha)/Lf), 1) * 180/math.pi  #degrees
    delta_remapped = remap(delta, -180, 180 , 0 , 1 )
    rospy.loginfo(delta_remapped)
    publish_vesc_commands(delta_remapped)





def publish_vesc_commands(data):

    if(dist(x_axis_pose, y_axis_pose, x_axis, y_axis) <= MIN_DIST):
        cmd_vel= 0
    else:
        cmd_vel =1500
    steering_angle = data
    pub_steer.publish(steering_angle)
    pub_vel.publish(cmd_vel)




if __name__ == '__main__':

    orientation = None
    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback, queue_size= 10)
    rospy.Subscriber("clicked_point",PointStamped, read_clicked_point_callback, queue_size= 10)

    rate = rospy.Rate(10)
    while not rospy.is_shutdown():

        calc_angle()
        rate.sleep()


