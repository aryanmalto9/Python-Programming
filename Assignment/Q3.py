# 3. A person enters three numbers. Write a program to find the largest number using nested ifelse statements.

a = int(input("Enter First number: "))
b = int(input("Enter Second Number: "))
c = int(input("Enter Third number: "))

if a>b:
    if a>c:
        print("a is Largest")
    else:
        print("c in largest")
elif b>a:
    if b>c:
        print("b is largest")
    else:
        print("c is largest")
else:
    print("invalid no.")