===============================================================
#### Here We run the car by predefined commands in python 
================================================================
    
It uses a Publisher Subscriber method to give inputs to the car. Control commands are defined in python code and it is published to Rosserial node Arduino.

         
Instructions to start: (copy paste the commands)
===================================================================================
* 1. Make sure car is in a proper position (to avoid accidental collision)
* 2. Turn on the Motor Switch
* 3. Start the ESC (press switch on ESC)
* 4. Check Arduino port    =====================> ls /dev/ttyACM*
* 5. Give Write permission to Serial Port ======> sudo chmod a+rw /dev/ttyACM0
* 6. Flash the .ino file in the Arduino

----------------------------Commands to run------------------------------

1. Open new Terminal and run ====> roscore      
3. Open new Terminal and run=====>rosrun rosserial_python serial_node.py /dev/ttyACM0
4. Open new Terminal, Go to script location & run===>  ./basic_motion.py





