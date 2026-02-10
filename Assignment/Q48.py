#48. Pattern + Condition
# Print the following pattern using nested loops:
# For even rows → print numbers,
# For odd rows → print stars (*).
# Example (for n = 5):

# *
# 1 2
# * * *
# 1 2 3 4
# * * * * *


n = int(input("Enter the number of rows: "))
for i in range(1, n + 1):
    if i % 2 == 0:  # Even row
        for j in range(1, i + 1):
            print(j, end=' ')
    else:  # Odd row
        for j in range(i):
            print('*', end=' ')
    print()  # Move to the next line