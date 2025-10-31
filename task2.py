from __future__ import division       #                           ''

import time     # import the time library for the sleep function
import brickpi3 # import the BrickPi3 drivers
from multiprocessing import Process

FULL_SPEED = 50
BP = brickpi3.BrickPi3()

BP.set_sensor_type(BP.PORT_1, BP.SENSOR_TYPE.TOUCH)
BP.set_sensor_type(BP.PORT_2, BP.SENSOR_TYPE.EV3_COLOR_COLOR)

colors = ["none", "Black", "Blue", "Green", "Yellow", "Red", "White", "Brown"]
color_speed = {
    "Green": 1.0,
    "Red": 0,
    "Blue": 0.5
}
def start(BrickPi):
    speed = 0
    while True:
        curr_color = colors[BrickPi.get_sensor(BP.PORT_2)]
        if curr_color in color_speed:
            speed = color_speed[curr_color]
        print("Speed: ", speed, " Color: ", curr_color)
        BP.set_motor_power(BP.PORT_A + BP.PORT_B + BP.PORT_C + BP.PORT_D, speed*FULL_SPEED)
        time.sleep(0.02)

while True:
    task = Process(target=start, args=(BP,))
    try:
        value = 0
        end = False
        last_click = time.time()
        threshold = 1
        while not value:
            value = BP.get_sensor(BP.PORT_1)

        task.start()
        while value:
            value = BP.get_sensor(BP.PORT_1)
        changes = 0
        while True:
            value = BP.get_sensor(BP.PORT_1)
            if value:
                if time.time() - last_click < threshold:
                    while value:
                        value = BP.get_sensor(BP.PORT_1)
                    task.terminate()
                    task.join()
                    BP.set_motor_power(BP.PORT_A + BP.PORT_B + BP.PORT_C + BP.PORT_D, 0)
                    break
                last_click = time.time()
            while value:
                value = BP.get_sensor(BP.PORT_1)
            time.sleep(0.02)

    except brickpi3.SensorError as error:
        print(error)



