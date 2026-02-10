# A bank offers different interest rates based on account type: Savings → 4%, Current → 3%,Fixed → 6%. Ask the user for account type and display the correct interest using match-case.

account_type = input("Enter account type (Savings/Current/Fixed): ")
match account_type:
    case "Savings":
        print("Interest rate is 4%")
    case "Current":
        print("Interest rate is 3%")        
    case "Fixed":
        print("Interest rate is 6%")
    case _:
        print("Invalid account type")
        print("Please enter a valid account type.")