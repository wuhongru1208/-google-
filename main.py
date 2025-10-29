import cv2
import numpy as np
import pyautogui
import gesture_utils
import keyboard_control
import HandTrackingModule as htm

# 設定攝影機與畫面參數
wCam, hCam = 640, 480
frameR = 100
smoothening = 7
plocX, plocY = 0, 0
clocX, clocY = 0, 0
clickDistance = 30
alreadyClick = False
clickCount = 0
length = 0
inside = False

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector = htm.handDetector(maxHands=1)
wScr, hScr = pyautogui.size()

duck_frame_count = 0
duck_threshold = 3

while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]  # 食指
        x2, y2 = lmList[12][1:] # 中指
        x_Index_PIP, y_Index_PIP = lmList[6][1:]
        """
        if frameR < x1 < (wCam - frameR) and frameR < y1 < (hCam - frameR):
            inside = True
        else:
            inside = False
        """
        fingers = detector.fingersUp()

        # ==== 模組化手勢處理 ====
        if gesture_utils.is_jump(fingers):
            print("跳躍")
            keyboard_control.press_jump()

        if gesture_utils.is_duck(fingers):
            print("蹲下")
            keyboard_control.press_duck()

        if gesture_utils.is_move_cursor(fingers) and inside:
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            pyautogui.moveTo(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        if gesture_utils.is_click(fingers) and inside:
            length, img, lineInfo = detector.findDistance(8, 12, img)
            if length < clickDistance and not alreadyClick:
                alreadyClick = True
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                pyautogui.click()
                clickCount += 1
            if length > clickDistance:
                alreadyClick = False
    else:
        fingers = [0, 0, 0, 0, 0]

    # 繪製介面與資訊
    cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)
    cv2.putText(img, str(clickCount), (5, 50), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 3)
    cv2.imshow("Image", img)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
