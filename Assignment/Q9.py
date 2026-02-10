# A traffic light color is entered (Red, Yellow, Green). Display the action: “Stop”, “Ready”, or “Go” using match-case.

t_color = input("Enter the Traffic color (Red/Yellow/Green): ")

match t_color:
    case "Red":
        print("Stop")
    case "Yellow":
        print("Ready")
    case "Green":
        print("Go")
    case _:
        print("Invalid, Please Renter")
        