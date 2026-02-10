# name = input("Enter the Name: ")
# clas = input("Enter the Class: ")

# sub1 = int(input("Enter the Marks of Sub 1 : "))
# sub2 = int(input("Enter the Marks of Sub 2 : "))
# sub3 = int(input("Enter the Marks of Sub 3 : "))

# total = sub1+sub2+sub3
# per = (total/3)*100

# if per >= 70:
#     div = ("Dist")
# elif per >=60:
#         div = ("First_class")
# elif per>=50:
#     div = ("Second_class")
# elif per>=40:
#     div = ("Pass")
# else:
#     div = ("Fail")

# print("Student name: ",name)
# print("Student calss: ",clas)
# print("Total marks: ",total)
# print("Percentage: ",per,"%")
# print("Grade: ",div)


# 2)	Write a syntax of match case with example
# eg = int(input("Enter day: "))
# match eg:
#     case 1:
#         print("Mon")
#     case 2:
#         print("Tue")
#     case 3:
#         print("wed")
#     case _:
#         print("Try again")


# # 4)Write a program in python to find factorial of given no using for statement
# num = int(input("Enter any num: "))
# fact = 1
# for i in range(1,num+1):
#     fact *=i
# print("Factorial of",i,"=",fact)


# 6)Explain nested for statement with example
# row= int(input("Enter the number to get tringal: "))

# for i in range(1,num +1):
#     for j in range(i):
#         print("*",end=" ")
#     print()



# Print multiplication tables
# num = int(input("Enter the num: "))

# for i in range(1,11):
#     print(num," x ",i," = ",(i*num))

# Print multiplication tables from 2 to 5 using nested for loops.
# num = int(input("Enter any num: "))
# for i in range(2,num+1):
#     print()
#     for j in range(1 , 11):
#         print(i,"x",j,"=",i*j) 


# a = print("llll")
# print(a)

# a = range(10)
# print(a)
# print(type(a))


# sam = ["Apple", 55, "Egg", 66]

# sam.insert("Fish")
# print(sam)

# sam.append("null")
# print(sam)

# sam.pop(2)
# print(sam)

# sam.remove(55)
# print(sam)

# print(len(sam))

# sam[1]="aryan"
# print(sam)



# a= int(input("Num: "))
# b= int(input("Num: "))


# def add(a,b):
#     print("Addition: ",a+b)
# add(a,b)


# def sub(a,b):
#     print("Subtraction: ",a-b)
# sub(a,b)


# def mul(a,b):
#     print("Multiplaction: ",a*b)
# mul(a,b)


# def div(a,b):
#     print("Devision: ",a/b)
# div(a,b)


# def mod(a,b):
#     print("Modules:",a%b)
# mod(a,b)


# def age(a):
#     if a>=18:
#         print("Eligible")
#     else:
#         print("not eligible")

# # age(18)



# def marks(a,b,c):
#     total=a+b+c
#     per=(total/300)*100

#     if per>=80:
#         div="Dist"
#     elif per>=60:
#         div="First class"
#     elif per>=40:
#         div="Second calss"
#     elif per>=33:
#         div="Pass"
#     else:
#         div="Fail"
    
#     print(total)
#     print(per)
#     print(div)

# # marks(33,44,55)

# day = int(input("Enter day: "))

# def week(day):
#     match day:
#         case 1 :
#             print("Mon")
#         case 2:
#             print("Tus")
#         case 3:
#             print("Wed")
#         case 4:
#             print("Thus")
#         case 5:
#             print("Fri")
#         case 6:
#             print("Sat")
#         case 7:
#             print("Sun")
#         case _:
#             print("Invalid no. Retry")
# week(day)


# with open('a.txt','w') as f:
#     f.write("hello")

# with open('a.txt','a') as f:
#     f.write("  hii")

# with open('a.txt','r') as f:
#     print(f.read())

# with open('C:\\Users\\aryan\\OneDrive\\Desktop\\.vscode\\Python\\Assignment\\Q46.py',"r") as File1:
#     print(File1.read())

# with open("a.txt","r") as x:
#     a=x.read()
# with open("b.txt","w") as x:
#     x.write(a)

# row= int(input("Enter the num:"))

# for i in range(1,row+1):
#     for j in range(i):
#         print("*",end=" ")
#     print( )
# print()     


with open("c.txt","r") as f:
    print(f.read())
