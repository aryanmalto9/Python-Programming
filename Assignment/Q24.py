#24. Print all prime numbers between 1 and 100 using only using nested loops.

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
prime_numbers = []

for number in range(1, 101):
    if is_prime(number):
        prime_numbers.append(number)
print("Prime numbers between 1 and 100 are:", prime_numbers)

