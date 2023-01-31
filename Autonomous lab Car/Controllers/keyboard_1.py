#!/usr/bin/env python
import rospy
import sys, select, termios, tty
from std_msgs.msg import Float64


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
  pub = rospy.Publisher('/commands/motor/speed', Float64,queue_size=1)
  rospy.init_node('key_teleop') 

  try:
    while(1):
       key = getKey()
       if key in keyBindings.keys():
          acc = keyBindings[key][0]
          steer = keyBindings[key][1]
       else:
          acc= 0
          steer = 0
          if (key == '\x03'):
            break

    
  except:
    print('error')
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)