# A person enters annual salary. Calculate tax based on: ≤2,50,000 → 0%, 2,50,001–5,00,000 → 5%, 5,00,001–10,00,000 → 20%, >10,00,000 → 30%.

sal = int (input("Enter the Annual salary: "))

if sal>=1000000:
    tax = (0.30)
    print("Tax 30%")
elif sal >=500000:
    tax = (0.20)
    print("Tax 20%")
elif sal >=250000:
    tax = (0.5)
    print("Tax 5%")
else:
    tax = (0)
    print("Tax 0%")

Final_salary = sal * (1 - tax)
print("Final_Salary After tax:",Final_salary)