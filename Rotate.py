'''
Rotation
Ethan Mason
11/03/25
This code will allow a user to input a degree and it will show the base angle <360
EX: if 450 is entered 90 will be the return value however if 90 is entered 90 will be the return value
'''

def adjust_rotation(degrees):
    if not isinstance(degrees, int):
        raise TypeError("Input must be an integer.")
    return degrees % 360