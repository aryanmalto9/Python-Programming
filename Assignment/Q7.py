# A student enters marks in three subjects. Assign grades: ≥90 → A, 75–89 → B, 50–74 → C,<50 → Fail using ladder if-else.

sub1 = int(input("Enter the marks of Subject_1: "))
sub2 = int(input("Enter the marks of Subject_2: "))
sub3 = int(input("Enter the marks of Subject_3: "))

total = sub1+sub2+sub3
per = total/3

if per>=90:
    dev="A"
elif per>=75:
    dev="B"
elif per>=50:
    dev="C"
else:
    dev="Fail"

print("Total marks:",total)
print("Percentage:",per)
print("Grades:",dev)
