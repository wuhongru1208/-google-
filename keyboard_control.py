# keyboard_control.py

import pyautogui
import time

def press_jump():
    pyautogui.press('space')

def press_duck():
    pyautogui.keyDown('down')  # 按住
    time.sleep(0.1)            # 等 0.1 秒（你可以調整長短）
    pyautogui.keyUp('down')    # 放開