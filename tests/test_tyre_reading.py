from lib.tyre_reading import TyreReading

# test that it's initialised with the 
# parameters we've set 

def test_constructs_with_parameters():
    tyre_reading = TyreReading(28, 3)
    assert tyre_reading.pressure == 28
    assert tyre_reading.depth == 3
