#Calculator

f =int(input ("Enter any 1 number :"))
s =int(input ("Enter any 2 number : "))

print ("... press the key for operation {+,-,*,/,%}....")
operator = input (" Enter operator : ")

if operator =="+":     # for addition
    print (f+s)
elif operator == "-":   # for subration 
    print (f-s)
elif operator == "*":     # for multiplaction 
    print (f*s)
elif operator == "/":       # for Division 
    print (f/s)
elif operator == "%":         # for remender 
    print (f%s)
else :
    print ("Invalid Operator")