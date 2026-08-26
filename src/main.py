def square(n):
    """Returns the square of a number."""
    return n ** 2

def is_even(n):
    """Returns True if a number is even, False otherwise."""
    return n % 2 == 0

def celsius_to_fahrenheit(c):
    """Converts Celsius to Fahrenheit."""
    return (c * 9/5) + 32
ls import square, is_even, celsius_to_fahrenheit

def main():
    try:
        # Prompt the user for a number
        user_input = input("Enter a number: ")
        number = float(user_input)
        
        # 1. Calculate and print the square
        num_square = square(number)
        print(f"The square of {number} is: {num_square}")
        
        # 2. Check and print whether it is even or odd
        # (Note: Even/Odd usually applies to integers, so we check the integer version)
        if number.is_integer():
            int_num = int(number)
            if is_even(int_num):
                print(f"The number {int_num} is Even.")
            else:
                print(f"The number {int_num} is Odd.")
        else:
            print(f"The number {number} is a decimal (not strictly an integer even/odd).")
            
        # 3. Convert and print Fahrenheit equivalent
        fahrenheit = celsius_to_fahrenheit(number)
        print(f"{number}°C is equal to {fahrenheit}°F")
        
    except ValueError:
        print("Invalid input. Please enter a valid numerical value.")

if __name__ == "__main__":
    main()
Use code with caution.
