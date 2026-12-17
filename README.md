
# Autonomous Multi-Robot Convoy Navigation Using LEGO Mindstorms EV3

**Georgia Southern University**  
Allen E. Paulson College of Engineering  
MENG 7136 – Mechatronics | Spring 2026

**Authors:** Yamral Kassanew Akele and Eray Ozen  
**Instructor:** Professor Biswanath Samanta

## Overview

This project presents the design and implementation of an autonomous multi-robot convoy system using LEGO Mindstorms EV3. The system integrates sensor-based feedback control, autonomous navigation, and decentralized leader-follower coordination without direct inter-robot communication.

## Robot Hardware

<p align="center">
  <img src="EV3_Robot_View_1.jpg" width="35%" alt="EV3 robot view 1">
  <img src="EV3_Robot_View_2.jpg" width="35%" alt="EV3 robot view 2">
</p>

<p align="center">
  <em>Figure 1. Developed LEGO Mindstorms EV3 robotic platform.</em>
</p>

### Hardware Components

- LEGO Mindstorms EV3 intelligent brick
- Fixed and rotating ultrasonic sensors
- Color sensor
- Gyroscopic sensor
- Touch sensor
- Two large servo motors for locomotion
- One medium motor for directional sensor scanning

## Programming and System Implementation

### 1. Target Following

Ultrasonic distance measurements and proportional speed control enable follower robots to track moving targets and regulate convoy spacing.

- Distance thresholds: 150–300 mm
- Proportional gain: 5
- Autonomous target searching and distance regulation

**[Source Code](target_following.py)** |
**[Demo Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Target_Following.mp4)**

### 2. Path Following and Obstacle Avoidance

Proportional control enables line tracking using color sensor feedback. Ultrasonic sensing supports obstacle detection, avoidance, and automatic path recovery.

<p align="center">
  <img src="Path_Following_Obstacle_Avoidance_Setup.png" width="45%" alt="Path following experimental setup">
</p>

<p align="center">
  <em>Figure 2. Path following and obstacle avoidance experimental setup.</em>
</p>

- Proportional gain: 1.6
- Driving speed: 50 mm/s
- Obstacle detection threshold: 150 mm
- Line-loss recovery timeout: 3 seconds

**[Source Code](path_following_obstacle_avoidance.py)** |
**[Demo Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Path_Following_Obstacle_Avoidance.mp4)**

### 3. Autonomous Maze Navigation

The maze navigation system integrates proportional-derivative (PD) control, dual ultrasonic sensing, right-hand-priority navigation, and gyroscope-based turning.

<p align="center">
  <img src="Maze_Navigation_Setup.jpg" width="55%" alt="Maze navigation experimental environment">
</p>

<p align="center">
  <em>Figure 3. Autonomous maze navigation experimental environment.</em>
</p>

#### PD Control Parameters

| Parameter | Value |
|---|---:|
| Proportional gain (Kp) | 0.4 |
| Derivative gain (Kd) | 0.6 |
| Desired wall distance | 120 mm |
| Driving speed | 60 mm/s |
| Turning speed | 40 deg/s |
| Maximum steering correction | 15 deg/s |

**[Source Code](maze_navigation.py)** |
**[Demo Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Maze_Navigation.mp4)**

## Experimental Demonstrations

| Module | Python Implementation | Demonstration |
|---|---|---|
| Target Following | [Source Code](target_following.py) | [Download Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Target_Following.mp4) |
| Path Following and Obstacle Avoidance | [Source Code](path_following_obstacle_avoidance.py) | [Download Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Path_Following_Obstacle_Avoidance.mp4) |
| Autonomous Maze Navigation | [Source Code](maze_navigation.py) | [Download Video](https://github.com/Yami2329/EV3-Autonomous-Robot-Navigation/releases/download/v1.0.0/Maze_Navigation.mp4) |

## Results and Conclusion

The experimental demonstrations indicate that the robots can regulate convoy spacing, follow predefined paths, avoid obstacles, and navigate structured maze environments using decentralized sensor-based control.

The project demonstrates the integration of sensors, actuators, embedded programming, and feedback control for autonomous multi-robot navigation.

## Future Improvements

- Inter-robot communication
- Advanced sensor fusion
- Control parameter optimization

## Technologies

Python · Pybricks MicroPython · LEGO Mindstorms EV3 · Embedded Systems · Feedback Control · Autonomous Robotics

## Acknowledgments

We gratefully acknowledge Professor Biswanath Samanta for his instruction and technical guidance throughout the MENG 7136 Mechatronics course at Georgia Southern University.

## Reference

Samanta, B. (2023). Introduction to Mechatronics: An Integrated Approach. Springer International Publishing, Cham, Switzerland.
