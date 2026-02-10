"""Accept a Password from the user and check whether it is strong or weak based on the
following rules:
 Minimum 8 characters
 At least one uppercase letter
 At least one lowercase letter
 At least one digit
 At least one special character (@, #, $, %, &, * etc.)"""

Pass = input("Enter your Password: ")
if len(Pass) < 8:
    print("Weak Pass: Minimum 8 characters required.")
else:
    has_upper   = any(c.isupper()    for c in Pass)
    has_lower   = any(c.islower()    for c in Pass)
    has_digit   = any(c.isdigit()    for c in Pass)
    has_special = any(c in "@#$%&*!" for c in Pass)

    if has_upper and has_lower and has_digit and has_special:
        print("Strong Password")
    else:
        print("Weak Password: Password must contain atleast one uppercase letter, one lowercase letter, one digit, and one special character.")
