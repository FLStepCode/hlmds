from gpiozero import MotionSensor, LED
import time 

pir = MotionSensor(17)
led = LED(27)

while True:
    print(pir.value)
    if pir.value:
        led.on()
    else:
        led.off()
    time.sleep(0.1)
