

from utils import square, is_even, celsius_to_fahrenheit, greet

name = input("Enter your name: ")
print(greet(name))

number = float(input("Enter a number: "))

print(f"Square: {square(number)}")

if is_even(int(number)):
    print("The number is Even.")
else:
    print("The number is Odd.")

print(f"Fahrenheit: {celsius_to_fahrenheit(number)}")


