from  datetime import date, datetime
class Tyre:
    def __init__(self, position):
       self.position = position
       self.history = []

    def add_reading(self, pressure, depth):
         reading = {
            "pressure": pressure,
            "depth": depth,
            'date': datetime.now().date()

        }
         self.history.append(reading)

    def latest_readings(self):
        print(self.history[-1])


class Car:
    
    POSITIONS = ["LF", "RF", "RL","RR"]    
    def __init__(self):
        #creates object with position-tyre instances pairs
        self.tyres = {position: Tyre(position) for position  in self.POSITIONS}

    def add_readings(self, position, pressure, depth):
       tyre = self.tyres[position]
       print(tyre)
       tyre.add_reading(pressure, depth)


Positions



car = Car()
print(car.tyres)
car.add_readings('LF', 28, 3)
print(car.tyres["LF"])
car.tyres["LF"].latest_readings()


