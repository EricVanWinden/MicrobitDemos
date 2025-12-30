from microbit import *
import math

# LED positions for 8 directions (N, NE, E, SE, S, SW, W, NW)
DIR_LEDS = [
    (2, 0),  # North
    (3, 1),  # NE
    (4, 2),  # East
    (3, 3),  # SE
    (2, 4),  # South
    (1, 3),  # SW
    (0, 2),  # West
    (1, 1)  # NW
]

while True:
    if button_a.was_pressed():
        heading = compass.heading()
        direction = int((heading + 22.5) // 45) % 8
        x, y = DIR_LEDS[direction]
        display.clear()
        display.set_pixel(x, y, 9)

    if button_b.was_pressed():
        compass.calibrate()
        display.clear()

    sleep(50)
