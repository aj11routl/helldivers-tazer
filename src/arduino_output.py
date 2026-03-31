import serial
import time

class ArduinoController:
    def __init__(self, port="COM3", baudrate=9600):
        self.arduino = serial.Serial(port, baudrate)
        time.sleep(2)  # allow Arduino to reset

    def trigger_event(self, event):
        self.arduino.write(f"{event}\n".encode())