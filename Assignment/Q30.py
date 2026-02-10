#30. Calculate sum of all even numbers and sum of all odd numbers separately between 1–50.

num= int(input("Enter the number:"))
even = 0
odd = 0
for i in range(1,num):
    if i%2==0:
        even+=i
        print(i)        
print("Sum of even:",even)
print()

for j in range(1, num):
    if j%2 !=0:
        odd+=j
        print(j)
print("Sum of odd:", odd)

