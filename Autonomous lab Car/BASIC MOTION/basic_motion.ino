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

int throttle=1500;
int steer=90;

void servo_throttle(int value) {
  delay(100);
  servo.writeMicroseconds(value);
  delay(100);
  servo.writeMicroseconds(1500);
}

void servo_cb(const geometry_msgs::Vector3& cmd_msg)
{

  throttle= cmd_msg.x;
  steer= cmd_msg.y;

  servo_throttle(throttle);
  servo1.write(steer);
  delay(5);
  
}

ros::Subscriber<geometry_msgs::Vector3> sub("basic_motion",servo_cb);

void setup()
{
  nh.initNode();
  nh.subscribe(sub);
  servo.attach(9);   //attach to pin 9 throttle
  servo1.attach(10);
}

void loop()
{
  nh.spinOnce();
  delay(5);
}
