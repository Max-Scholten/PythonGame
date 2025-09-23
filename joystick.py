import serial

class ArduinoJoystick:
    def __init__(self, port, baudrate=9600, deadzone=100):
        self.ser = serial.Serial(port, baudrate, timeout=1)
        self.deadzone = deadzone
        self.last_data = {"x": 0, "y": 0, "a": 0, "b": 0}

    def read_input(self):
        """Read one line of data from Arduino and parse into dict"""
        try:
            line = self.ser.readline().decode().strip()
            if not line:
                return None
            x, y, a, b = map(int, line.split(","))
            self.last_data = {"x": x, "y": y, "a": a, "b": b}
            return self.last_data
        except Exception:
            return None

    def get_direction(self):
        """Return 'UP', 'DOWN', 'LEFT', 'RIGHT' or None based on joystick input"""
        data = self.read_input()
        if not data:
            return None

        x, y = data["x"], data["y"]

        # Deadzone check
        if abs(x) < self.deadzone:
            x = 0
        if abs(y) < self.deadzone:
            y = 0

        # Decide direction
        if y > 0:
            return "UP"
        elif y < 0:
            return "DOWN"
        elif x > 0:
            return "RIGHT"
        elif x < 0:
            return "LEFT"
        else:
            return None
