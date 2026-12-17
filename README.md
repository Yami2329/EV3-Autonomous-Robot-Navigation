
# Autonomous Multi-Robot Convoy Navigation Using LEGO Mindstorms EV3

**Georgia Southern University**  
Allen E. Paulson College of Engineering  
MENG 7136 – Mechatronics | Spring 2026

**Authors:** Yamral Kassanew Akele and Eray Ozen  
**Instructor:** Professor Biswanath Samanta

## Overview

This project presents the design and implementation of an autonomous multi-robot convoy system using LEGO Mindstorms EV3. The system integrates sensor-based feedback control, autonomous navigation, and decentralized leader-follower coordination without direct inter-robot communication.

## Robot Hardware

The robotic platform integrates:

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

### 2. Path Following and Obstacle Avoidance

Proportional control enables line tracking using color sensor feedback. Ultrasonic sensing supports obstacle detection, avoidance, and automatic path recovery.

### 3. Autonomous Maze Navigation

The maze navigation system integrates:

- Proportional-derivative (PD) control
- Dual ultrasonic sensing
- Right-hand-priority navigation
- Gyroscope-based turning
- Autonomous intersection decisions and dead-end recovery

## Source Code and Experimental Demonstrations

| Module | Source Code | Demonstration |
|---|---|---|
| Target Following | target_following.py | Video |
| Path Following and Obstacle Avoidance | path_following_obstacle_avoidance.py | Video |
| Maze Navigation | maze_navigation.py | Video |

## Results

The experimental demonstrations indicate that the robots can regulate convoy spacing, follow predefined paths, avoid obstacles, and navigate structured maze environments using decentralized sensor-based control.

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
