# A store provides discounts based on purchase amount: ≥5000 → 20%, 2000–4999 → 10%,<2000 → 0%. Calculate the final bill amount.

total = float(input("Enter the total amount: "))

if total >= 5000:
    discount_rate = 0.20
    print("20% Discount")
elif total >= 2000:
    discount_rate = 0.10
    print("10% Discount")
else:
    discount_rate = 0.0
    print("0% Discount")

final_amount = total * (1 - discount_rate)
print("Final bill amount:", final_amount)