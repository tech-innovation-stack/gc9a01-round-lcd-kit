# 圓形螢幕顯示一行字（CircuitPython）
# 需要：adafruit_gc9a01a.mpy 和 adafruit_display_text 資料夾，放進 CIRCUITPY/lib/

import time

import board
import busio
import displayio
import terminalio
import vectorio
from adafruit_display_text import label
from adafruit_gc9a01a import GC9A01A
from fourwire import FourWire

SCL_PIN = board.GP2
SDA_PIN = board.GP3
DC_PIN = board.GP4
CS_PIN = board.GP5
RST_PIN = board.GP6

ROTATION = 0  # 畫面方向：0、90、180、270
SWAP_RED_BLUE = False  # 三個圓點由左到右不是紅、綠、藍時改成 True

displayio.release_displays()
spi = busio.SPI(clock=SCL_PIN, MOSI=SDA_PIN)
bus = FourWire(
    spi, command=DC_PIN, chip_select=CS_PIN, reset=RST_PIN, baudrate=10_000_000
)
display = GC9A01A(bus, width=240, height=240, rotation=ROTATION)
if SWAP_RED_BLUE:
    bus.send(0x36, bytes([0x40]))

group = displayio.Group()
text = label.Label(terminalio.FONT, text="Hello!", scale=4, color=0xFFFFFF)
text.anchor_point = (0.5, 0.5)
text.anchored_position = (120, 100)
group.append(text)

for x, color in ((80, 0xFF0000), (120, 0x00FF00), (160, 0x0000FF)):
    palette = displayio.Palette(1)
    palette[0] = color
    group.append(vectorio.Circle(pixel_shader=palette, radius=14, x=x, y=160))

display.root_group = group

while True:
    time.sleep(1)
