from microbit import *
import random
import music

THRESHOLD = 1500

# A short "rolling dice" sound sequence
ROLL_SOUND = ['C4:2', 'E4:2', 'G4:2', 'C5:2']


def get_image(n):
    if n == 1:
        return Image("00000:"
                     "00000:"
                     "00900:"
                     "00000:"
                     "00000")
    elif n == 2:
        return Image("90000:"
                     "00000:"
                     "00000:"
                     "00000:"
                     "00009")
    elif n == 3:
        return Image("90000:"
                     "00000:"
                     "00900:"
                     "00000:"
                     "00009")
    elif n == 4:
        return Image("90009:"
                     "00000:"
                     "00000:"
                     "00000:"
                     "90009")
    elif n == 5:
        return Image("90009:"
                     "00000:"
                     "00900:"
                     "00000:"
                     "90009")
    elif n == 6:
        return Image("90009:"
                     "00000:"
                     "90009:"
                     "00000:"
                     "90009")
    else:
        return Image("00000:"
                     "00000:"
                     "00000:"
                     "00000:"
                     "00000")


while True:
    x = accelerometer.get_x()
    y = accelerometer.get_y()
    z = accelerometer.get_z()

    magnitude = abs(x) + abs(y) + abs(z)

    if magnitude > THRESHOLD:
        music.play(ROLL_SOUND)
        random.seed(magnitude)
        n = random.randint(1, 6)
        dots = get_image(n)
        display.show(dots)

    if button_a.is_pressed():
        display.clear()

    sleep(50)
