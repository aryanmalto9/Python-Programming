# Accept a single character and determine if it is a vowel or consonant.

char = input("Enter a single character: ")
vowels = 'aeiouAEIOU'
if len(char) == 1 and char.isalpha():
    if char in vowels:
        print(f"{char} is a Vowel.")
    else:
        print(f"{char} is a Consonant.")