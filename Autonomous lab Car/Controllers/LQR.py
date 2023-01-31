#!/usr/bin/env python3

#LQR controller for steering angle correction 
import math
import rospy
from std_msgs.msg import Float64
from geometry_msgs.msg import PoseStamped    #continuous pose/orientation from slam
from sensor_msgs.msg import Imu   
import control as ctrl
import numpy as np
import matplotlib.pyplot as plt
import datetime as dt
from scipy.signal import lfilter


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


def clip(data, min, max):

    if (data<min):
        data =min
    elif (data>max):
        data=max
    return data


#Fixed Paramters
m = 3.5
lf = 0.15
lr = 0.15
l=lf+lr
Cf = 90624
Cr = 90624
Iz= 1500
Ts = 0.1
mu = 0.5 #friction coefficient
g= 9.8
max_sideslip = math.atan(0.02*mu*g)






fig = plt.figure()



x_axis_pose =0
y_axis_pose =0

xs = []
ys = []

u = np.matrix([[0],[0]])  # Initialization of Control Input


def state_space_model():

# Control Input : steering angle correction(X(0)), Moment Mz(X(1))
#States : Sideslip (state 1) and yaw angle(state 2)

    V= 2
    a11 = -2*((Cf+Cr)/(m*V))
    a12 = -1-(((2*Cf*lf)-(2*Cr*lr))/m*V*V)
    a21 = -2*(((lf*Cf)-(lr*Cr))/Iz)
    a22 = -2*(((lf*lf*Cf)+(lr*lr*Cr))/Iz*V)

    b1 = (2*Cf)/(m*V)
    b2 = (2*Cf*lf)/Iz
    b3 = 0
    b4 = 1/Iz

    #State Space 

    A = np.matrix([[a11,a12],[a21 ,a22]])
    B = np.matrix([[b1,b3],[b2 ,b4]])
    C = np.matrix([[0,1],[(V*a11) , (V*(a12+1))]])
    D = np.matrix([[0, 0],[V*b1,0]])
    sys = ctrl.StateSpace(A, B, C, D)
    Q = np.matrix([[1, 0],[0,1]])
    R = np.matrix([[1, 0],[0,1]])
    K, S, E = ctrl.lqr(sys, Q, R)
    #rospy.loginfo(K)
    return K
    #publish_ros_commands(delta_corrected)
    #delta_corrected_remap = remap(delta_corrected,0,180,0,1)
    #Y = np.add(np.matmul(C,X),np.matmul(D,u))
  



def read_car_pose_callback(data):
  
    #States : Sideslip (state 1) and yaw angle(state 2)

    global x_axis_pose
    global y_axis_pose

    x_axis_pose_prev = x_axis_pose
    y_axis_pose_prev = y_axis_pose

    x_axis_pose = round(data.pose.position.x,2)
    y_axis_pose = round(data.pose.position.y,2)

    lin_vel_x = round(((x_axis_pose - x_axis_pose_prev)),2)
    lin_vel_y = round(((y_axis_pose - y_axis_pose_prev)),2)

    try:
        sideslip = math.atan(lin_vel_y/lin_vel_x)    #State 1 (-pi to +pi)
    except ZeroDivisionError:
        sideslip = 0
    
    sideslip_degrees = (sideslip*180)/math.pi
    #rospy.loginfo(sideslip_degrees)
   
    yaw_value = round(data.pose.orientation.z,2)
    yaw_angle_degrees = round(remap(yaw_value, -1,+1,-180,+180),1)
    yaw_angle_radian = round(yaw_angle_degrees*(math.pi/180),2)  #State 2 (-pi to +pi)
    #rospy.loginfo(yaw_angle_radian)

    #Compute control input
    X = np.matrix([[sideslip],[yaw_angle_radian]])
    #rospy.loginfo(X)
    K= state_space_model()
    u = np.matmul(-K,X)
    delta_correction = float((u[0]*180)/math.pi)
    rospy.loginfo(delta_correction)
    
    ys.append(delta_correction)
    xs.append(dt.datetime.now().strftime('%S.%f'))
    plt.plot(xs,ys)
    plt.ylim(-60,60)
    plt.title("Control Input(Correction Angle)")
    publish_ros_commands(delta_correction)
    #rospy.loginfo(delta_correction)
    #rospy.loginfo(delta_corrected)
    #rospy.loginfo(delta_remapped)
    

def publish_ros_commands(delta_correction):

    #Reference Commands
    #steering_correction convert to appropriate control command
    #delta correction is in degrees (-180,+180-------->0-0.5)
    delta_ref = 0
    delta = delta_ref + delta_correction
    delta_remapped = remap(delta,-180,180,0,1)
    rospy.loginfo(delta_remapped)
    vel= 2500*2       #2 m/s
    pub_vel.publish(vel)
    pub_steer.publish(delta)


if __name__ == '__main__':

    rospy.init_node('global_plan_node',anonymous=True)
    rospy.Subscriber("slam_out_pose",PoseStamped, read_car_pose_callback, queue_size= 1000)
    #rospy.Subscriber("clicked_point",PointStamped, read_clicked_point_callback, queue_size= 10)
    #rospy.Subscriber("camera/imu",Imu, read_camera_imu)
  
    rate = rospy.Rate(10)
    while not rospy.is_shutdown():

        # Write loop code
        #publish_ros_commands()
        rate.sleep()
    
    plt.show()

