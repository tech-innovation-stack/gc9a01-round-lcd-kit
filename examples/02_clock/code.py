# 圓形時鐘（CircuitPython）
# 需要：adafruit_gc9a01a.mpy 和 adafruit_display_text 資料夾，放進 CIRCUITPY/lib/
# 開發板斷電後不會記住時間，每次插電都從 START_TIME 開始走。

import math
import time

import board
import busio
import displayio
import terminalio
import vectorio
from adafruit_display_text import label
from adafruit_gc9a01a import GC9A01A
from fourwire import FourWire

START_TIME = (10, 8, 0)  # 起始時間：時、分、秒

SCL_PIN = board.GP2
SDA_PIN = board.GP3
DC_PIN = board.GP4
CS_PIN = board.GP5
RST_PIN = board.GP6

ROTATION = 0  # 畫面方向：0、90、180、270
SWAP_RED_BLUE = False  # 秒針不是紅色而是藍色時改成 True

CENTER = 120

displayio.release_displays()
spi = busio.SPI(clock=SCL_PIN, MOSI=SDA_PIN)
bus = FourWire(
    spi, command=DC_PIN, chip_select=CS_PIN, reset=RST_PIN, baudrate=10_000_000
)
display = GC9A01A(bus, width=240, height=240, rotation=ROTATION)
if SWAP_RED_BLUE:
    bus.send(0x36, bytes([0x40]))


def solid(color):
    palette = displayio.Palette(1)
    palette[0] = color
    return palette


def hand_points(turn, length, width):
    """指針的四個角；turn 是轉了幾圈，0 指向 12 點，0.25 指向 3 點。"""
    angle = 2 * math.pi * turn
    dx, dy = math.sin(angle), -math.cos(angle)
    corners = ((-width, -12), (width, -12), (width, length), (-width, length))
    return [
        (round(along * dx - side * dy), round(along * dy + side * dx))
        for side, along in corners
    ]


def add_hand(length, width, color):
    hand = vectorio.Polygon(
        pixel_shader=solid(color),
        points=hand_points(0, length, width),
        x=CENTER,
        y=CENTER,
    )
    face.append(hand)
    return hand


face = displayio.Group()

for hour in range(1, 13):
    angle = 2 * math.pi * hour / 12
    x = CENTER + round(100 * math.sin(angle))
    y = CENTER - round(100 * math.cos(angle))
    if hour % 3 == 0:
        number = label.Label(terminalio.FONT, text=str(hour), scale=2, color=0xFFFFFF)
        number.anchor_point = (0.5, 0.5)
        number.anchored_position = (x, y)
        face.append(number)
    else:
        face.append(vectorio.Circle(pixel_shader=solid(0x808080), radius=3, x=x, y=y))

hour_hand = add_hand(50, 4, 0xFFFFFF)
minute_hand = add_hand(78, 3, 0xFFFFFF)
second_hand = add_hand(86, 1, 0xFF0000)
face.append(vectorio.Circle(pixel_shader=solid(0xFF0000), radius=6, x=CENTER, y=CENTER))

display.root_group = face

offset = START_TIME[0] * 3600 + START_TIME[1] * 60 + START_TIME[2] - time.time()
shown = None

while True:
    now = (time.time() + offset) % 43200
    if now != shown:
        shown = now
        hour_hand.points = hand_points(now / 43200, 50, 4)
        minute_hand.points = hand_points((now % 3600) / 3600, 78, 3)
        second_hand.points = hand_points((now % 60) / 60, 86, 1)
    time.sleep(0.05)
