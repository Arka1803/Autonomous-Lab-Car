#if defined(ARDUINO) && ARDUINO >= 100
     #include "Arduino.h"
#else
     #include <WProgram.h>
#endif


#include <ros.h>
#include <Servo.h>
#include <geometry_msgs/Vector3.h>


ros::NodeHandle nh;
Servo servo; //denotes throttle
Servo servo1; //denotes steering angle
void servo_cb(const geometry_msgs::Vector3& cmd_msg)
{
  
  if(cmd_msg.x==1 && cmd_msg.y==0)
  {
    servo.writeMicroseconds(1540);
    servo1.write(90);
    delay(200);
    servo.writeMicroseconds(1500);
    servo1.write(90);
    }
  else if(cmd_msg.x==1 && cmd_msg.y==-1)
  {
    servo.writeMicroseconds(1540);
    servo1.write(45);
    delay(200);
    servo.writeMicroseconds(1500);
    servo1.write(90);
    
    }
  else if(cmd_msg.x==1 && cmd_msg.y==1)
  {
    servo.writeMicroseconds(1540);
    servo1.write(135);
    delay(200);
    servo.writeMicroseconds(1500);
    servo1.write(90);
    
    }
  else if(cmd_msg.x==-1 && cmd_msg.y==0)
  {
    servo.writeMicroseconds(1440);
    servo1.write(90);
    delay(200);
    servo.writeMicroseconds(1500);
    servo1.write(90);
    
    }
  else
  {
    
    }
  
  //digitalWrite(13,HIGH-digitalRead(13)); //toggle LED
}

ros::Subscriber<geometry_msgs::Vector3> sub("teleop",servo_cb);

void setup()
{
  pinMode(13,OUTPUT);
  nh.initNode();
  nh.subscribe(sub);
  servo.attach(9);   //attach to pin 9
  servo1.attach(10);
  
  
}

void loop()
{
  nh.spinOnce();
  delay(5);
}
