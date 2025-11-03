'''
Main
Ethan Mason
11/3/25
This code will ask for user input and use the function from the roate file to find the degrees.
'''

from Rotate import adjust_rotation

def main():
    try:
        user_input = input("Enter rotation in degrees (integer only): ")
        degrees = int(user_input)
        adjusted = adjust_rotation(degrees)
        print(f"Adjusted rotation: {adjusted}")
    except ValueError:
        print("Error: Input must be an integer.")
main()