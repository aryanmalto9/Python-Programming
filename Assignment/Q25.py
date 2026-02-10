#25. Accept a number and calculate the sum of its digits using a while loop.

num = int(input("Enter the number: "))
sum_of_digits = 0

while num > 0:
    digit = num % 10
    sum_of_digits= sum_of_digits + digit
    num = num // 10
print("Sum of the digits is:", sum_of_digits)