import serial

class ArduinoJoystick:
    def __init__(self, port="COM3", baudrate=9600, threshold=150):
        """
        Sluit joystick aan via Arduino Nano
        :param port: Seriële poort (bv. 'COM3' op Windows, '/dev/ttyUSB0' op Linux)
        :param baudrate: Baudrate (moet overeenkomen met Arduino sketch)
        :param threshold: gevoeligheid rondom midden
        """
        self.ser = serial.Serial(port, baudrate, timeout=1)
        self.threshold = threshold
        self.center = 512  # middenstand joystick (0-1023)

    def read_input(self):
        """Leest ruwe data (x, y, knop A, knop B) van Arduino"""
        if self.ser.in_waiting > 0:
            line = self.ser.readline().decode(errors="ignore").strip()
            try:
                x, y, a, b = map(int, line.split(","))
                return {"x": x, "y": y, "a": a, "b": b}
            except:
                return None
        return None

    def get_direction(self):
        """Geeft 'UP', 'DOWN' of None terug"""
        data = self.read_input()
        if not data:
            return None

        y = data["y"]

        if y < self.center - self.threshold:
            return "UP"
        elif y > self.center + self.threshold:
            return "DOWN"
        else:
            return None
