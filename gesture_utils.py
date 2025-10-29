# gesture_utils.py
import math

def distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def is_jump(fingers):
    """
    判斷是否為跳躍手勢（五指張開）
    """
    return fingers == [1, 1, 1, 1, 1]

def is_duck(fingers):
    """
    最基本的蹲下判斷：
    如果五根手指都是 0（都收起來），就認為是蹲下。
    """
    return fingers == [0, 0, 0, 0, 0]

def is_move_cursor(fingers):
    """
    判斷是否為滑鼠移動手勢（僅食指伸直）
    """
    return fingers[1] == 1 and all(f == 0 for i, f in enumerate(fingers) if i != 1)

def is_click(fingers):
    """
    判斷是否為點擊手勢（食指與中指同時伸直）
    """
    return fingers[1] == 1 and fingers[2] == 1 and fingers[0] == 0 and fingers[3] == 0 and fingers[4] == 0
