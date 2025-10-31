from __future__ import division       #                           ''

import time     # import the time library for the sleep function
import brickpi3 # import the BrickPi3 drivers
SPEED = 50
BP = brickpi3.BrickPi3()

BP.set_sensor_type(BP.PORT_1, BP.SENSOR_TYPE.TOUCH)
try:
    value = 0
    while not value:
        try:
            value = BP.get_sensor(BP.PORT_1)
        except brickpi3.SensorError:
            pass
    speed = 1 * SPEED
    BP.set_motor_power(BP.PORT_A + BP.PORT_B + BP.PORT_C + BP.PORT_D, speed)
    changes = 0
    while True:
        print("Val=", value, "Speed =" ,speed)
        try:
            if BP.get_sensor(BP.PORT_A) != value:
                value = not value
                changes += 1
            if changes == 2:
                speed = not speed
                BP.set_motor_power(BP.PORT_A + BP.PORT_B + BP.PORT_C, speed * SPEED)
                changes = 0
        except brickpi3.SensorError as error:
            print(error)
            value = 0
        time.sleep(0.02)

except KeyboardInterrupt: # except the program gets interrupted by Ctrl+C on the keyboard.
    BP.reset_all()
