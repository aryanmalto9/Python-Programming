#47. Nested Decision + Loop
# A company wants to calculate bonus for employees based on experience and salary:
#  Experience ≥ 10 years → 10% bonus
#  Experience 5–9 years → 5% bonus
#  Experience < 5 years → no bonus
# Also, repeat the process for 5 employees and display total bonus amount paid by the
# company.

total_bonus = 0
for emp in range(5):
    experience = int(input(f"Enter experience (in years) for employee {emp + 1}: "))
    salary = float(input(f"Enter salary for employee {emp + 1}: "))
    
    if experience >= 10:
        bonus = 0.10 * salary
    elif 5 <= experience < 10:
        bonus = 0.05 * salary
    else:
        bonus = 0.0
    
    total_bonus += bonus
    print(f"Bonus for employee {emp + 1}: {bonus:.2f}")
    
print(f"Total bonus paid by the company: {total_bonus:.2f}")