

class Tyre:
    POSITIONS = [Frontleft, FrontRight, Rearleft, RearRight]
    def __init__(self, position):
        #raise ValueError if position not in POSITIONS
        self.position = position
        self._history = []
        pass

    def add_reading(self, pressure, depth):
        #parameters: 
        # pressure: tyre pressure
        # depth: tread depth
        # returns: None
        # side effects:  constructs a TyreReading and adds to history
        pass

    def last_reading():
        #parameters: none
        # returns: last reading from _history else [] or none?
        pass

    def all_readings():
        #returns: all in history ?
        pass