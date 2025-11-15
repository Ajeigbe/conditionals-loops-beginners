#Even or odd, this code block asks the user for input and checks if it is even or odd
# Ask the user for a number
num = int(input("Enter a number: "))

# Check if it is even or odd
if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")
