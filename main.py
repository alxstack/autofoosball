from machine import Pin
import time

board = "A"

if board == "A":
    rods = [1, 2]
    length = [171, 247]
else:
    rods = [4, 6]
    length = [101, 174]

slide_step = [Pin(25, Pin.OUT), Pin(32, Pin.OUT)]
slide_dir = [Pin(26, Pin.OUT), Pin(33, Pin.OUT)]
spin_step = [Pin(27, Pin.OUT), Pin(18, Pin.OUT)]
spin_dir = [Pin(13, Pin.OUT), Pin(19, Pin.OUT)]
switch = [Pin(34, Pin.IN), Pin(36, Pin.IN)]
magnet = [Pin(35, Pin.IN), Pin(39, Pin.IN)]
motors = Pin(23, Pin.OUT, value=1)
stop = Pin(21, Pin.IN, Pin.PULL_UP)

slide_in = [1, 1]
spin_right = [1, 1]

homed = [False, False]
pos = [0, 0]
angle = [0, 0]


def stop_pressed(p):
    motors.value(1)
    homed[0] = False
    homed[1] = False


stop.irq(stop_pressed, Pin.IRQ_FALLING)


def step(pin, wait):
    if stop.value() == 0:
        raise Exception("stop button")
    pin.value(1)
    time.sleep_us(wait)
    pin.value(0)
    time.sleep_us(wait)


def slide(r, steps, wait):
    if steps > 0:
        slide_dir[r].value(slide_in[r])
    else:
        slide_dir[r].value(1 - slide_in[r])
    for i in range(abs(steps)):
        step(slide_step[r], wait)
    pos[r] = pos[r] + steps
    time.sleep_ms(50)


def spin(r, steps, wait):
    if steps > 0:
        spin_dir[r].value(spin_right[r])
    else:
        spin_dir[r].value(1 - spin_right[r])
    for i in range(abs(steps)):
        step(spin_step[r], wait)
    angle[r] = angle[r] + steps
    time.sleep_ms(50)


def home(r):
    homed[r] = False
    if switch[r].value() == 1:
        slide(r, 240, 1000)
    if switch[r].value() == 1:
        raise Exception("switch is stuck")

    slide_dir[r].value(1 - slide_in[r])
    count = 0
    while switch[r].value() == 0:
        step(slide_step[r], 1000)
        count = count + 1
        if count > (length[r] + 12) * 40:
            raise Exception("cant find switch")
    pos[r] = -20
    time.sleep_ms(50)
    slide(r, 220, 1000)

    if magnet[r].value() == 0:
        spin(r, -200, 2000)
    if magnet[r].value() == 0:
        raise Exception("magnet always on")
    spin_dir[r].value(spin_right[r])
    count = 0
    while magnet[r].value() == 1:
        step(spin_step[r], 2000)
        count = count + 1
        if count > 1900:
            raise Exception("cant find magnet")
    count = 0
    while magnet[r].value() == 0:
        step(spin_step[r], 2000)
        count = count + 1
        if count > 400:
            raise Exception("magnet always on")
    time.sleep_ms(50)
    spin(r, -(count // 2), 2000)
    angle[r] = 0
    homed[r] = True


def do(words):
    cmd = words[0]
    r = rods.index(int(words[1]))

    if cmd == "test":
        homed[r] = False
        motors.value(0)
        slide(r, 120, 1000)
        spin(r, 89, 2000)
    elif cmd == "home":
        motors.value(0)
        home(r)
    elif not homed[r]:
        print("home it first")
        return
    elif cmd == "slide":
        mm = int(words[2])
        if mm < 0:
            mm = 0
        if mm > length[r]:
            mm = length[r]
        slide(r, mm * 40 - pos[r], 300)
    elif cmd == "spin":
        deg = int(words[2])
        if deg < -180:
            deg = -180
        if deg > 180:
            deg = 180
        spin(r, round(deg * 4.444) - angle[r], 300)
    elif cmd == "kick":
        spin(r, -178 - angle[r], 300)
        spin(r, 222 - angle[r], 300)
        spin(r, 0 - angle[r], 300)
    else:
        print("what?")
        return
    print("done")


print("foosball test")
print("test 2, home 2, slide 2 100, spin 2 45, kick 2, off")

try:
    while True:
        words = input("> ").split()
        if words == ["off"]:
            motors.value(1)
            homed = [False, False]
        elif len(words) > 1:
            try:
                do(words)
            except (ValueError, IndexError):
                print("what?")
            except Exception as e:
                motors.value(1)
                homed = [False, False]
                print("STOPPED:", e)
finally:
    motors.value(1)
