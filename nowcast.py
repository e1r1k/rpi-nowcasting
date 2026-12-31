import os
import time

import assets.drawbergen
import assets.cloud_s_1
import assets.cloud_s_2
import assets.cloud_l_1
import assets.cloud_l_2
from rgbmatrix import RGBMatrix, RGBMatrixOptions, graphics
import fetch_nowcast

WIDTH = 80
WINDOW_MIN = 90
STEP = fetch_nowcast.STEP_MINUTES

# Adjust these to match your assets and background
SMALL_W = 12
LARGE_W = 20
CLOUD_Y = 2
TEXT_Y = 39  # text baseline

SMALL = (assets.cloud_s_1, assets.cloud_s_2)
LARGE = (assets.cloud_l_1, assets.cloud_l_2)

font = graphics.Font()
font.LoadFont(os.path.join(os.path.dirname(__file__), "rpi-rgb-led-matrix/fonts/7x13.bdf"))
WHITE = graphics.Color(255, 255, 255)

options = RGBMatrixOptions()
options.rows = 40
options.cols = WIDTH
options.hardware_mapping = "adafruit-hat"
options.gpio_slowdown = 1
options.disable_hardware_pulsing = True
options.brightness = 50

matrix = RGBMatrix(options=options)


def is_large(shower):
    # Long AND a fair amount of water. Tune to taste.
    return shower["duration_min"] >= 20 and shower["total_mm"] >= 1.0


def draw_showers(canvas, showers, frame):
    next_free_x = 0
    for shower in showers:
        large = is_large(shower)
        frames, width = (LARGE, LARGE_W) if large else (SMALL, SMALL_W)

        # Left = now, right = 90 minutes from now
        start_min = shower["start"] * STEP
        x = round(start_min / WINDOW_MIN * (WIDTH - width))

        if x < next_free_x:  # would overlap the previous cloud
            continue
        frames[frame].draw(canvas, x, CLOUD_Y)
        next_free_x = x + width


def draw_label(canvas, showers):
    if not showers:
        return
    minutes = showers[0]["start"] * STEP
    text = "now" if minutes == 0 else f"{minutes}m"
    graphics.DrawText(canvas, font, 1, TEXT_Y, WHITE, text)


def main():
    canvas = matrix.CreateFrameCanvas()
    frame = 0
    showers = []
    have_data = False

    while True:
        print("Re-fetching nowcast")
        try:
            series = fetch_nowcast.get_nowcast()[:WINDOW_MIN // STEP]
            have_data = any(rate is not None for rate in series)
            showers = fetch_nowcast.find_showers(series)
        except Exception as e:
            print("Fetch failed:", e)
            have_data = False
            showers = []

        end_time = time.time() + 5 * 60
        while time.time() < end_time:
            canvas.Clear()
            assets.drawbergen.draw(canvas)
            if have_data:
                draw_showers(canvas, showers, frame)
                draw_label(canvas, showers)
            else:
                graphics.DrawText(canvas, font, 1, TEXT_Y, WHITE, "?")
            canvas = matrix.SwapOnVSync(canvas)

            frame = 1 - frame
            time.sleep(0.5)


if __name__ == "__main__":
    main()