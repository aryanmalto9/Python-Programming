# Enter day number (1–7). Using match-case, display the name of the day (1 → Monday, 2 → Tuesday … 7 → Sunday).

Day = int(input("Enter Week day NO. from 1 to 7: "))

match Day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thrusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid")