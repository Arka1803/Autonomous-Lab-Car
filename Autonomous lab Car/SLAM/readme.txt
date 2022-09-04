===============================================================
Here We will Run Hector SLAM using Lidar and Map the Enviromnent
================================================================
        

Instructions to start: (copy paste the commands)
===================================================================================
1. Make sure Lidar is connected to Jetson USB port.
2. Check Serial Port =====>ls /dev/ttyUSB*

----------------------------Commands to run------------------------------

1. Open new Terminal and run ====> roscore      
2. In your catkin workspace run =====>source /devel/setup.bash
3. Give Permission to Serial Port =====>sudo chmod 666 /dev/ttyUSB0 
4. Run in New terminal===========>roslaunch rplidar_ros rplidar.launch
5. Run in new terminal===========>roslaunch hector_slam_launch tutorial.launch
6. RVIZ should open up with SLAM data








