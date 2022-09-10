#!/usr/bin/env python
import rospy
from std_msgs.msg import Int32
from sensor_msgs.msg import LaserScan

FRONT_ANGLE = 190 # 188

def obstacle_detection(msg):
    threshold =  2
    pass_width = 12

    FOV = 180 + pass_width # in degrees
    
    start_angle, end_angle = FRONT_ANGLE - FOV // 2, FRONT_ANGLE + FOV // 2
    sensor_data = list(msg.ranges[start_angle: end_angle + 1]) + [0]
    gap = 0
    directions = []
    for angle in range(len(sensor_data)):
        if sensor_data[angle] >= threshold:
            gap += 1
        else:
            if gap >= pass_width:
                directions.append(angle - gap // 2)
            gap = 0
    
    steering_angle = -1
    minm_rotation = float('inf')
    for direction in directions:
        rotation = abs(90 - direction)
        if minm_rotation > rotation:
            minm_rotation = rotation
            steering_angle = 180 - direction

    rospy.loginfo("steering_angle : %s\n", steering_angle)
    pub = rospy.Publisher('ob_detection', Int32, queue_size=10)
    pub.publish(steering_angle)

if __name__ == '__main__':
    rospy.init_node('detection_mech', anonymous=False)
    rospy.Subscriber("scan", LaserScan, obstacle_detection)
    rospy.spin()
