#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, UltrasonicSensor, GyroSensor
from pybricks.parameters import Port, Stop
from pybricks.tools import wait
from pybricks.robotics import DriveBase

ev3 = EV3Brick()

# Hardware setup
front_sensor = UltrasonicSensor(Port.S4)
right_sensor = UltrasonicSensor(Port.S1)
gyro = GyroSensor(Port.S2)
neck_motor = Motor(Port.A)
left_motor = Motor(Port.C)
right_motor = Motor(Port.B)

robot = DriveBase(left_motor, right_motor, wheel_diameter=55.5, axle_track=104)

# Motion parameters
DRIVE_SPEED = 60
TURN_SPEED = 40
NECK_SPEED = 400

# PD control parameters
IDEAL_DIST = 120
KP = 0.4
KD = 0.6
MAX_TURN_RATE = 15

last_error = 0

# Initialization
ev3.speaker.beep()
wait(1000)
gyro.reset_angle(0)
wait(500)
neck_motor.reset_angle(0)

right_ignore = 0

# Gyro-based turning
def gyro_turn(target_angle):
    gyro.reset_angle(0)
    wait(100)
    if target_angle > 0:
        robot.drive(0, TURN_SPEED)
        while gyro.angle() < target_angle - 3:
            wait(10)
    else:
        robot.drive(0, -TURN_SPEED)
        while gyro.angle() > target_angle + 3:
            wait(10)
    robot.stop()
    wait(300)

# PD wall following
def calculate_correction(left, right):
    global last_error

    if left < 300 and right < 300:
        error = (right - left) / 2
    elif left < 300:
        error = IDEAL_DIST - left
    elif right < 300:
        error = right - IDEAL_DIST
    else:
        last_error = 0
        return 0

    p_term = error * KP
    d_term = (error - last_error) * KD

    correction = p_term + d_term

    last_error = error

    return max(min(correction, MAX_TURN_RATE), -MAX_TURN_RATE)

# Navigation loop
while True:

    # Navigation loop
    while True:

        neck_motor.run_target(NECK_SPEED, 0)
        wait(50)
        # Front obstacle detection
        f_dist = front_sensor.distance()

        if f_dist < 150:
            break

        neck_motor.run_target(NECK_SPEED, -55)
        wait(50)
        # Left-side scan
        l_dist_scan = front_sensor.distance()

        # Fixed right-side sensor reading
        r_dist_fast = right_sensor.distance()

        neck_motor.run_target(NECK_SPEED, 0, wait=False)

        # Right-hand-priority navigation
        if right_ignore > 0:
            right_ignore -= 1
        elif right_ignore == 0 and r_dist_fast > 500:
            robot.stop()
            wait(100)
            robot.straight(50)
            gyro_turn(90)
            robot.straight(100)
            right_ignore = 8
            continue

        # PD steering correction
        correction = calculate_correction(l_dist_scan, r_dist_fast)

        robot.drive(DRIVE_SPEED, correction)
        wait(30)

    robot.stop()
    wait(200)

    neck_motor.run_target(NECK_SPEED, -90)
    wait(150)
    # Intersection scanning
    l_dist_full = front_sensor.distance()

    neck_motor.run_target(NECK_SPEED, 90)
    wait(150)
    r_dist_full = front_sensor.distance()

    neck_motor.run_target(NECK_SPEED, 0, wait=False)

    # Intersection decision
    if l_dist_full > 400 and r_dist_full > 400:
        if r_dist_full > l_dist_full:
            gyro_turn(90)
            right_ignore = 8
        else:
            gyro_turn(-90)

    elif l_dist_full > 400:
        gyro_turn(-90)

    elif r_dist_full > 400:
        gyro_turn(90)
        right_ignore = 8

    else:

        # Dead-end recovery
        robot.straight(-120)
        gyro_turn(180)

    robot.straight(100)
    wait(50)

