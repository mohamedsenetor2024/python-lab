

from utils import square, is_even, celsius_to_fahrenheit

# Ask the user for a number
number = float(input("Enter a number: "))

# Display results
print(f"Square: {square(number)}")

if is_even(int(number)):
    print("The number is Even.")
else:
    print("The number is Odd.")

print(f"Fahrenheit: {celsius_to_fahrenheit(number)}")