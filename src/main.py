# main.py
from screen_capture import ScreenCapture
from detector import DamageDetector
#from arduino_output import ArduinoController
import time

def main():
    # Initialize input, detector, and output
    source = ScreenCapture()
    detector = DamageDetector()
    #output = ArduinoController(port="COM3", baudrate=9600)  # Change COM as needed

    while True:
        frame = source.get_frame()
        if frame is None:
            continue

        if detector.detect_damage(frame):
            print("Damage detected!")
            #output.trigger_event("DAMAGE")

        time.sleep(0.01)  # tiny delay to prevent CPU overload

if __name__ == "__main__":
    main()