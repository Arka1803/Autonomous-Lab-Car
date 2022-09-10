#######SCRIPTS FOR AUTONOMOUS LABCAR


* 1. basic_motion1.py ----> A basic publisher subscriber node for publishing commands to car
* 2. obstacle_detection.py -----> Detects obstacles
* 3. free_roam.py ------> Implementation of a Lidar scan based gap following algorithm 
     (uses obstacle_detection script)
* 4. keyboard.py ----->control commands from W,S,A,D keys
* 5. trajectory.py ------>tracks the (X,Y) position of car and plots a graph.
* 6. slam_pose_yaw_moving_average.py----> From SLAM estimates orientation and position
