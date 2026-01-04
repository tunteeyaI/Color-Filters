import cv2
import numpy as np

webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Couldn't open webcam")
    exit()

print("Press the keys to change effects")
print("o-original | g-gray | b-blue | n-green | r-red")
print("c-canny edge | s-sobel | e-end")

mode = "original"

while True:
    status, frame = webcam.read()
    if not status:
        print("Could not read frame")
        break

    if mode == "gray":
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    elif mode == "blue":
        output = frame.copy()
        output[:, :, 1] = 0
        output[:, :, 2] = 0
    elif mode == "green":
        output = frame.copy()
        output[:, :, 0] = 0
        output[:, :, 2] = 0
    elif mode == "red":
        output = frame.copy()
        output[:, :, 0] = 0
        output[:, :, 1] = 0
    elif mode == "canny":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        output = cv2.Canny(gray, 50, 84)
    elif mode == "sobel":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        output = cv2.convertScaleAbs(cv2.magnitude(sobelx, sobely))
    else:
        output = frame

    cv2.imshow("Webcam Effects", output)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('e'):
        break
    elif key == ord('o'):
        mode = "original"
    elif key == ord('g'):
        mode = "gray"
    elif key == ord('b'):
        mode = "blue"
    elif key == ord('n'):
        mode = "green"
    elif key == ord('r'):
        mode = "red"
    elif key == ord('c'):
        mode = "canny"
    elif key == ord('s'):
        mode = "sobel"

webcam.release()
cv2.destroyAllWindows()
