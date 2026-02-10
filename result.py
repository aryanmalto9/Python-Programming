
"""
num = int(input("Enter a number: "))

factorial = 1

# Using for loop
for i in range(1, num + 1):
    factorial *= i

print(f"Factorial of {num} is: {factorial}")

"""

"""Write a Program in python to accept student name, class and mark of 3 subjects calculate its total, per and grade, if per>=70 then dist., if per>60 then first-class, if per>50 then second class, if per>40 then pass else fail"""

s_name=input("ENTER STUDENT NAME: ")
s_class=input("ENTER STUDENT NAME: ")

sub1=int(input("makrs 1: "))
sub2=int(input("makrs 2: "))
sub3=int(input("makrs 3: "))

total = sub1+sub2+sub3
per=total/3

if per >=70:
    div=("Dist")
elif per >60:
    div=("first calss")
elif per>50:
    div=("second class")
elif per >40:
    div=("pass")
else:
    div=("fail")

print("student name:  ",s_name)
print("student class: ",s_class)
print("Total marks:   ",total)
print("Percentage:    ",per,"%")
print("Grade:         ",div )