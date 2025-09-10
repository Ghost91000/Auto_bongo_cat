import cv2
import numpy as np
import mouse
import time
from win32api import keybd_event
import win32con
import random
from PIL import ImageGrab
import os, sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Read the template
template = cv2.imread(resource_path("box.bmp"), 0)

# Store width and height of template in w and h
w, h = template.shape[::-1]

# Specify a threshold
threshold = 0.8

#ImageShow.show(ImageGrab.grab(all_screens=True))

def check_chest():
    pil_file = ImageGrab.grab(all_screens=True)
    numpy_arr = np.array(pil_file)
    image = cv2.cvtColor(numpy_arr, cv2.COLOR_RGB2BGR)
    cv2.imwrite('screenshot.png', image)
    # Read the main image
    img_rgb = cv2.imread('screenshot.png')
    # Convert it to grayscale
    img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)
    # Perform match operations.
    res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
    # Store the coordinates of matched area in a numpy array
    loc = np.where(res >= threshold)
    # Draw a rectangle around the matched region.
    for pt in zip(*loc[::-1]):
        cv2.rectangle(img_rgb, pt, (pt[0] + w, pt[1] + h), (0, 255, 255), 2)
        x, y = mouse.get_position()
        mouse.move(pt[0] + w / 2, pt[1] + h / 2)
        time.sleep(0.01)
        mouse.click('left')
        time.sleep(0.01)
        mouse.move(x, y)
        print("find box and loot")
    print("chek")

tm = int(time.time())
keys = [0x86]
while True:
    if int(time.time()) - tm >= 20:
        check_chest()
        tm = int(time.time())
    temp_key = random.choice(keys)
    keybd_event(temp_key,0,0,0)
    time.sleep(random.uniform(0.015,0.07))
    keybd_event(temp_key, 0, win32con.KEYEVENTF_KEYUP, 0)
    time.sleep(random.uniform(0.015,0.07))
