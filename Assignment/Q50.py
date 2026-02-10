# A tuple contains marks of 10 students.
# Write a program to print:
#  Highest and lowest marks
#  Average marks
#  Count of students who scored ≥ 75

marks=(33,44,55,66,77,88,99,100,85,75)

h=max(marks), min(marks)
print(h)

a=sum(marks)/len(marks)
print(a)

c=0
for i in marks:
    if i>=75:
        c+=1    
print(c)