#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, ColorSensor, UltrasonicSensor)
from pybricks.parameters import Port
from pybricks.tools import wait
from pybricks.robotics import DriveBase

# Initialize EV3 brick
ev3 = EV3Brick()

# Initialize sensors
obstacle_sensor = UltrasonicSensor(Port.S4)
line_sensor = ColorSensor(Port.S2)

# Initialize motors
scan_motor = Motor(Port.A)
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)

# Initialize drive base
robot = DriveBase(left_motor, right_motor, wheel_diameter=55.5, axle_track=104)

# Distance thresholds (mm)
max_dis = 300
min_dis = 150
amp = 5

while True:
    distance = obstacle_sensor.distance()

    # Maintain distance within desired range
    if (distance > min_dis) and (distance < max_dis):
        while (distance > min_dis) and (distance < max_dis):
            robot.drive(amp * (distance - min_dis), 0)
            distance = obstacle_sensor.distance()

    # If too close, move backward
    elif distance < min_dis:
        while distance < min_dis:
            robot.drive(amp * (distance - min_dis), 0)
            distance = obstacle_sensor.distance()

    # If target is lost, rotate to search
    else:
        robot.drive(0, 100)

    wait(10)
