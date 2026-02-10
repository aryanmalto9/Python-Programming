#Write a python program to find whether the first number is greater than or equal to the second number or not.

"""
f=int(input("Enter first number: "))
s=int(input("Enter second number: "))

c=f>=s
print(c)
"""

day = int(input("Enetr Day: "))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")
