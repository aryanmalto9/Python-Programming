# A number is entered. Check if it is divisible by both 2 and 3 using nested if-else.

num = int(input("Enter the number: "))

if num%2==0:
    if num%3==0:
        print("Is Divisible by both 2 and 3")
    else: 
        print ("Divisible by 2 but not by 3")
elif num%3 == 0:
    print("Divisible by 3 but not by 2")
else:
    print("Not divisible Any")