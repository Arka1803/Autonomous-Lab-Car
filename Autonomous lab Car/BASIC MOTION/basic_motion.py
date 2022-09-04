#!/usr/bin/env python
import rospy
from std_msgs.msg import Int32
from geometry_msgs.msg import Vector3





def send_data():

    throttle=1500
    steer=120
    
    rospy.init_node('motion_node', anonymous=False)
    pub = rospy.Publisher('/basic_motion',Vector3, queue_size=10)
    
    rate = rospy.Rate(10) # 10hz

    data=Vector3()
    data.x=throttle
    data.y=steer

    while not rospy.is_shutdown():

        pub.publish(data)
        rate.sleep() 


if __name__ == '__main__':
    try:
        send_data()
    except rospy.ROSInterruptException:
        pass

    
    