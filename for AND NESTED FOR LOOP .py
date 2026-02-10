
# n= int(input("enter the num "))
# for i in range(1,n+1):
#         for j in range(i):
#             print("*",end="")
#         print()    


# n= int(input("enter the num "))
# for i in range(n,0,-1):
#         for j in range(i):
#             print("*",end="")
#         print()    


# still working.........

# n= int(input("enter the num "))
# for i in range(1,n+1):
#         for j in range(i):
#             print("*",end=" " )


row  = int(input("enter the first num"))
col  = int(input("enter the second num"))

matrix = []
print ("enter row :")
for i in range(row):
    row=[]
    for j in range(col):
        row.append(int(input()))
        matrix.append(row)
print("the matrix is :")
for i in range(row):
        for j in range(col):
            print(matrix[i][j],end=" ")
        print()





    