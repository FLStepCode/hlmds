from gpiozero import MotionSensor, LED
import cv2
import time 
from math import *

face_cascade = cv2.CascadeClassifier("opencv/data/haarcascades/haarcascade_frontalface_default.xml")

pir = MotionSensor(17)
led = LED(27)
old_x, old_y = 0, 0

key_press = 0

while True:
    time.sleep(0.1)
    print(pir.value)
    if pir.value:

        cv2.namedWindow("preview")
        vc = cv2.VideoCapture(0)

        if vc.isOpened():
            rval, frame = vc.read()
        else:
            rval = False

        while rval:
            print(pir.value)
            cv2.imshow("preview", frame)
            rval, frame = vc.read()
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 0), 2)
                if abs(old_x - x) + abs(old_y - y) > 20:
                    led.on()
                else:
                    led.off()
                old_x, old_y = x, y
                break
            key = cv2.waitKey(20)
            if key == 27 or (pir.value == 0):
                if key == 27:
                    key_press = 1
                break
        if key_press == 1:
            break
        cv2.destroyWindow("preview")
        vc.release()
