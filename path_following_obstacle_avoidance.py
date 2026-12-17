#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase

ev3 = EV3Brick()

# Sensors
line_sensor = ColorSensor(Port.S2)
obstacle_sensor = UltrasonicSensor(Port.S4)

# Motors
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)
robot = DriveBase(left_motor, right_motor, wheel_diameter=55.5, axle_track=104)

# Line tracking parameters
BLACK = 6
WHITE = 44
threshold = (BLACK + WHITE) / 2
DRIVE_SPEED = 50
PROPORTIONAL_GAIN = 1.6

# Obstacle detection threshold (mm)
OBSTACLE_DIST = 150

# Line-loss timeout (ms)
LINE_LOST_MS = 3000

ev3.speaker.beep()

lost_timer = StopWatch()
lost_timer.reset()
avoiding = False

while True:

    # Obstacle avoidance
    if not avoiding and obstacle_sensor.distance() < OBSTACLE_DIST:
        avoiding = True
        robot.stop()

        # Obstacle bypass / realignment
        robot.turn(-45)
        robot.straight(370)
        robot.turn(90)

        # Reacquire line
        robot.drive(100, 0)
        while line_sensor.reflection() > threshold:
            wait(10)

        robot.straight(40)
        robot.stop()
        # Obstacle bypass / realignment
        robot.turn(-45)

        avoiding = False
        lost_timer.reset()

    elif not avoiding:
        reading = line_sensor.reflection()

        # Line loss detection
        if reading < threshold:

            lost_timer.reset()

        elif reading > WHITE - 5:

            no_obstacle = obstacle_sensor.distance() > 500

            if no_obstacle and lost_timer.time() > LINE_LOST_MS:
                robot.stop()
                ev3.speaker.beep(frequency=1000, duration=300)

                # Search for line
                robot.turn(110)

                robot.drive(DRIVE_SPEED, 0)
                while line_sensor.reflection() > threshold:
                    wait(10)
                robot.stop()

                lost_timer.reset()
        else:

            lost_timer.reset()

        # Proportional line following
        deviation = reading - threshold
        turn_rate = PROPORTIONAL_GAIN * deviation
        robot.drive(DRIVE_SPEED, turn_rate)

    wait(10)
