#Q. A program to calculate the employ salaray if permanant increas by 20% or tamporary increase by 10%.

while True:
    sal = int(input("Enter employ's Salary: "))
    ch = int(input("1 for Permanant, 2 for Temporary: "))

    # Check for Permanant
    if ch==1:  
        inc=sal+(sal*0.2)
        dec=sal*0.03
        total=inc-dec
        print("After increasing 20% :", total)

    # Check for Temporary
    elif ch==2:
        inc=sal+(sal*0.1) 
        dec=sal*0.02
        total=inc-dec
        print("After increasing 10% :", total)

    else:
        print("Invalid Input")
        print("Please enter either 1 or 2")

    # Ask if user wants to continue
    again = input("Do you want to calculate again? (yes/no): ").strip().lower()
    if again == "no":
        print("Goodbye!")
        break