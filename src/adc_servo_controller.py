from hal import hal_servo as servo
from hal import hal_adc as adc
import time
import spidev #import SPI library

def main():
    adc.init()
    servo.init()

    while(1):
        raw = adc.get_adc_value(1)
        print("adc value is "+ str(raw))
        angle = int(180/1023 * (1023-raw)) #gradient * max value will be angle 0
        servo.set_servo_position(angle)
        time.sleep(0.05)

# Main entry point
if __name__ == "__main__":
    main()

