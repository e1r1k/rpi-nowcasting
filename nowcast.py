import os
import time
import drawbergen
from rgbmatrix import RGBMatrix, RGBMatrixOptions, graphics

def hex_color(code):
    code = code.lstrip("#")
    return graphics.Color(*(int(code[i:i+2], 16) for i in (0, 2, 4)))

def spixel(canvas, x, y, color):
    canvas.SetPixel(x, y, color.red, color.green, color.blue)

font = graphics.Font()
font.LoadFont(os.path.join(os.path.dirname(__file__), "rpi-rgb-led-matrix/fonts/7x13.bdf"))

options = RGBMatrixOptions()
options.rows = 40
options.cols = 80
options.hardware_mapping = "adafruit-hat"
options.gpio_slowdown = 1
options.disable_hardware_pulsing = True
options.brightness = 50

matrix = RGBMatrix(options=options)
canvas = matrix.CreateFrameCanvas()  



while True:
    canvas.Clear()
    drawbergen.draw(canvas)
    

    canvas = matrix.SwapOnVSync(canvas)   # show the finished frame
    time.sleep(0.05)