Autonomous Mini Car

A 1/8-scale autonomous vehicle project combining mechanical design, embedded systems, and ROS 2 software for autonomous navigation and perception.

Project Overview

This project aims to build a small autonomous car platform capable of LiDAR-based SLAM and navigation. The system integrates custom mechanical design (TIG-welded aluminum chassis), brushless motor drivetrain, and a ROS 2 software stack running on a Raspberry Pi 4.

Key Components

Hardware


Chassis: Custom TIG-welded 6061-T6 aluminum frame (22" × 9.5")
Drive: Flipsky FSESC 6.7 70A ESC, sensored brushless motor, Traxxas Slash 2WD drivetrain
Steering: DS3225 servo
Power: Zeee 3S LiPo battery
Compute: Raspberry Pi 4 (Ubuntu Server 22.04 + ROS 2 Humble)


Perception


Lidar: RPLIDAR A1M8 (360° scanning)


Software Stack


ROS 2 Humble
Foxglove Studio (visualization)
Tailscale (remote access)