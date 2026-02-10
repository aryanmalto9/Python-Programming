#Q. Program to accept 5 product, if it is Non-Veg+5% or Veg+10%.


for i in range(5):
    name = input(f"Enter product {i+1} name: ")
    price = float(input(f"Enter price of {name}: "))
    type_ = input("Enter type (1 for Veg/2 for Non-Veg): ").strip().lower()

    if type_ == "1":
        final_price = price + (price * 0.10)
        print(f"{name} (Veg): Final price = {final_price}")
    elif type_ == "2":
        final_price = price + (price * 0.05)
        print(f"{name} (Non-Veg): Final price = {final_price}")
    else:
        print("Invalid type entered. Please enter either 'Veg' or 'Non-Veg'.")