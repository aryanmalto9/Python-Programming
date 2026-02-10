#20. Accept a number and calculate its factorial using while loop.


num = int(input("Enter the number: "))
fat =1
for i in range(1, num+1):
    fat= fat*i
print("Factorial:",fat)