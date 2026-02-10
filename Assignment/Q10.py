# A user enters age and income. Check if he is eligible for a personal loan (age ≥21 and income ≥30000).

age = int(input("Enter the age: "))
income = int(input("Enter the Income: "))

if age>=21:
    if income>=30000:
        print("Is Eligible")
    else:
        print("Not Eligible")
else:
    print("Retry")