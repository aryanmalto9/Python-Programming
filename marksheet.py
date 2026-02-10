# Q. Program to generate marksheet for 5 subjects usr=ing arrays

# Taking input for 5 subjects
marks = []
for i in range(1, 6):
    mark = float(input( "Enter marks for subject " + str(i) + ": "))
    marks.append(mark)

# Calculating total and percentage
total = sum(marks)
percentage = total / 5

# Determining the division
if percentage >= 75:
    division = "Distinction"
elif percentage > 60:
    division = "First Division"
elif percentage > 50:
    division = "Second Division"
elif percentage > 40:
    division = "Third Division"
else:
    division = "Fail"

# Printing the Marksheet

for i, mark in enumerate(marks, start=1):
    print("Subject:",i, mark )
    
print("Total Marks:", total)
print("Percentage:",percentage,"%")
print("Result:", division)
