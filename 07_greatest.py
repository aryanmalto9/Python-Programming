#Write a program to find the greatest of four numbers entered by the user.

f=int(input("Enter first number: "))
s=int(input("Enter second number: "))
t=int(input("Enter third number: "))
fo=int(input("Enter fourth number: "))

if (f>=s) and (f>=t) and (f>=fo):
    print(f,"is greatest")

elif(s>=f) and (s>=t) and (s>=fo):
    print(s,"is greatest")
 
elif(t>=f) and (t>=s) and (t>=fo):
    print(t, "is greatest")

else:
    print(fo, "is greatest")
    