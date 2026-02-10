# A school has marks of 5 students stored in a list. Print each student’s marks using a for loop.


marks = []
for i in range(5):
    mark = int(input(f"Enter the marks for student {i+1}: "))
    marks.append(mark)
for i in range(5):
    print(f"Marks of student {i+1}: {marks[i]}")
     