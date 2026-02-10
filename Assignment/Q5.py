# 5. The user enters a year. Write a program to check whether it is a leap year. (Leap year → divisible by 4, but not by 100 unless divisible by 400).

year = int(input("Enter the year: "))

if year%4 == 0:
    print(year, "is Leap year")
else:
    print(year, "is not leap year")