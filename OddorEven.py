# To find the user given number is Odd or even.

# Prompt the user to input a number
number = int(input("Enter a number: "))

# Check if the number is odd or even
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")