# A student enters marks of 5 subjects. Check if Subject_1 student has passed all subjects (marks≥33).

sub1=int(input("Enter Subject_1 Marks: "))
sub2=int(input("Enter Subject_2 Marks: "))
sub3=int(input("Enter Subject_3 Marks: "))
sub4=int(input("Enter Subject_4 Marks: "))
sub5=int(input("Enter Subject_5 Marks: "))

if sub1>=33 and sub2>=33 and sub3>=33 and sub4>=33 and sub5>=33:
    print("Student has passed all the Subject* ")
else:
    print("Fail")
    print("Student has failed in one or more subjects.")
    print("Please try again.")
