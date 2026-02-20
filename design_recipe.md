# {{PROBLEM}} Multi-Class Planned Design Recipe

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a car owner
So that I can keep a record of details about my tyres
I want to keep track of the tyres individually, by their position on my car

As a car owner
So that I have the two important pieces of data for a tyre
I want to be able to record both tyre pressure and tyre tread depth

As a car owner
So that I have a history of tyre readings
I want to be able to keep a record of historical readings, when those were, as well as current readings

As a car owner
So that I can see the details of my car at a glance
I want to list the tyres' positions, latest readings and when those were
®

## 2. Design the Class System

_Consider diagramming out the classes and their relationships. Take care to
focus on the details you see as important, not everything. The diagram below
uses asciiflow.com but you could also use excalidraw.com, draw.io, or miro.com_

```
                                                                 
                                                                        
                                                                     
                                                                     
              ┌────────────────────────────────────────────────┐     
              │                                                │     
              │     car                                        │     
              │                                                │     
              │     - tyres   {tp:Tyre}                        │     
              │                                                │     
              │     - add_readings(position, pressure, depth)  │     
              │                                                │     
              │     - latest_readings()                        │     
              │                                                │     
              │     - history()?                               │     
              │                                                │     
              └────────────────────────┬───────────────────────┘     
                                       │                             
                                       │                             
                                       │ owns 4 tyres                
                                       │                             
                                       │                             
                                       │                             
                     ┌─────────────────▼─────────────────────┐       
                     │                                       │       
                     │      Tyre(position)                   │       
                     │       - check valid position          │       
                     │       - position                      │       
                     │       - reading_history               │       
                     │                                       │       
                     │       - add_reading(pressure,d-pth)   │       
                     │          - create TyreReading         │       
                     │       - last_reading( )               │       
                     │       - history()?                    │       
                     └──────────────┬────────────────────────┘       
                                    │                                
                                    │                                
                                    │                                
                                    │   Tyre owns many TyreReadings  
                                    │                                
                                    │                                
                                    │                                
                                    │                                
                          ┌─────────▼──────────────────────┐         
                          │                                │         
                          │                                │         
                          │    TyreReading(pressure, depth)│         
                          │                                │         
                          │    -pressure                   │         
                          │    -depth                      │         
                          │    -date                       │         
                          │                                │         
                          │                                │         
                          └────────────────────────────────┘         
                                                                     
                                                                     
                                                                 
                                                                 
```

_Also design the interface of each class in more detail._

```python

class TyreReading:
    # User-facing properties:
    # 
    def __init__(self, pressure, depth):
        self.pressure = pressure
        self.depth = depth
        self.date = datetime.now()
        pass # No code here yet
    
    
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


class Car:
      POSITIONS = [Frontleft, FrontRight, Rearleft, RearRight]
    def __init__()
        self.tyres: {} # {position:Tyre instance }    
        pass

    def add_tyre(self, tyre):
        #params: 
        #tyre: instance of tyre class
            
       #     returns: nothings
       #side effect:   adds tyre instance to _tyres if not already added
       pass


    def record_reading(self, position, pressure, depth):
        #parameters:
        # position: tyre position
        # pressure:
        # depth
        #side effect: adds readings to tyreReading history
        pass

    def view_latest_readings(self):
        #returns: list of latest readings for each tyre
        pass
    


```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
# EXAMPLE

"""
Given a library
When we add two tracks
We see those tracks reflected in the tracks list
"""
library = MusicLibrary()
track_1 = Track("Carte Blanche", "Veracocha")
track_2 = Track("Synaesthesia", "The Thrillseekers")
library.add(track_1)
library.add(track_2)
library.tracks # => [track_1, track_2]
```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# EXAMPLE

"""
Given a track with a title and an artist
We see the title reflected in the title property
"""
track = Track("Carte Blanche", "Veracocha")
track.title # => "Carte Blanche"
```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._
