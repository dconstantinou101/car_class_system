from datetime import datetime

class TyreReading:
    def __init__(self, pressure, depth):
        self.pressure = pressure
        self.depth = depth
        self.date = datetime.now()
    