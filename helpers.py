
# Python Week 5 Assignment - My Own Module

# Import math module
import math

# Function to calculate the number of tables needed
def tables_needed(people, seats):
    return math.ceil(people / seats)

# Function to welcome a person
def welcome(name):
    return f"Welcome to PLP, {name}!"

# Run this code only when helpers.py is executed directly
if __name__ == "__main__":
    print(tables_needed(10, 4))
