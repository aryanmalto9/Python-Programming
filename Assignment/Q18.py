# 18. Accept a number from the user and print its multiplication table up to 10.

num = int(input("Enter the number: "))

for i in range(1, 11):
    print(num,"x",i,(num*i))
