#46. A company stores employee salaries in a dic􀆟onary. Print employees earning above 50,000.


salaries = {
    'Alice': 60000, 
    'Bob': 45000,
    'Charlie': 52000,
    'David': 48000,
    'Eve': 75000
}
print("Employees earning above 50,000:")
for employee, salary in salaries.items():
    if salary > 50000:
        print(f"{employee}: {salary}")
        print("This employee earns above 50,000.")
        print()
        