#27. Print multiplication tables from 2 to 5 using nested for loops.

num = int(input("Enter a number to print multiplication tables from 2 to : "))


for table in range(2, num+1):
    print("Multiplication Table for:",table)
    for i in range(1, 11):
        result = table * i
        print(table,"x",i,"=",result)
    print() 