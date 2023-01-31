#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float64
import sys, select, termios, tty
keyBindings = {
  'w':(1,0),
  'd':(1,-1),
  'a':(1,1),
  's':(-1,0),
}

def getKey():
   tty.setraw(sys.stdin.fileno())
   select.select([sys.stdin], [], [], 0)
   key = sys.stdin.read(1)
   termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
   return key


if __name__=="__main__":
  settings = termios.tcgetattr(sys.stdin)
  rospy.init_node('vesc_control_keyboard', anonymous=False)
  pub = rospy.Publisher('/commands/servo/position', Float64, queue_size=10)
  pub1 = rospy.Publisher('/commands/motor/speed', Float64, queue_size=10)
  throttle_msg = Float64()
  servo_msg =Float64()

  motor_speed = 0
  servo_pos = 0.5
 
 
try:
   while(1):
      key = getKey()
      if key in keyBindings.keys():
         servo_pos  = keyBindings[key][0]
         motor_speed= keyBindings[key][1]
      else:
         motor_speed = 0
         servo_pos = 0
         if (key == '\x03'):
            break
       
      if motor_speed==1 & servo_pos ==0:
         throttle_msg=1500
         servo_msg= 0.5
      if motor_speed==-1 & servo_pos==0:
         throttle_msg=1500
         servo_msg= 0.5
      if motor_speed==1 & servo_pos==1:
         throttle_msg=2000
         servo_msg= 1
      if motor_speed==1 & servo_pos==-1:
         throttle_msg=2000
         servo_msg= 0      

except:
    print('error')

finally:
   pub.publish(servo_msg)
   pub1.publish(throttle_msg)
   termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)




