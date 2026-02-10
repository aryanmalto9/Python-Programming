# Write a program to input marks of 5 subjects and calculate the average. If the average is greater than or equal to 33, print "pass", otherwise print "fail".

f_s=float(input("Enter marks of first subject: "))
s_s=float(input("Enter marks of second subject: "))
t_s=float(input("Enter marks of third subject: "))
fo_s=float(input("Enter marks of forth subject: "))
ft_s=float(input("Enter marks of fifth subject: "))

total=(f_s+s_s+t_s+fo_s+ft_s)/5

if total<=33:
   print(total,"%", "fail")
  
elif total<=45: 
   print(total,"%", "Just Pass", "D Grade_Work Hard")

elif total<=60: 
   print(total, "%", "Pass", "C Grade_Good")

elif total<=75:
   print(total, "%", "Pass", "B Grade_Very Good")
    
elif total<=90:
   print(total, "%", "Pass", "A Grade")

else:
   total>=90
   print(total, "%", "A++ Excellent")               

    