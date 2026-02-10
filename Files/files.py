# 1) Write a Python program to create a text file and write user input into it.
# text = input("Enter the Text: ")
# with open("a.txt","w") as f:
#     f.write(text)


# # # 2) Write a program to read a text file and display its content.
# with open("a.txt","r") as f:
#     print(f.read())


# # 3) Write a Python program to append data to an existing file.
# with open("a.txt","w") as f:
#     f.write("\nAppending")
#     print("Done")


# 4) Write a program to count lines, words, and characters in a file.
# with open("a.txt","r") as f:
#     cont = f.read()
#     lines = cont.splitlines()
#     words = cont.split()
#     print("Lines: ",len(lines))
#     print("Words: ",len(words))
#     print("Chr: ",len(cont))


# 5) Write a program to read a file line by line.
# with open("a.txt","r") as f:
#     for line in f:
#         print(line,end=" ")


# 6) Write a program to copy content of one file into another.
# with open("a.txt","r") as f:
#     a=f.read()
# with open("b.txt","w") as f2:
#     f2.write(a)
# print("File Copied")


# 7) Write a program to check if a file exists or not.
# import os
# if os.path.exists("a.txt"):
#     print("File Exist")
# else:
#     print("Don't Exist")


# 8) Write a program to handle FileNotFoundError exception.
# try:
#     with open("c.txt","r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("File not found!")


# # 9) Write a program to write a list of names into a file.
# names = ["Aryan","Ravi","Sandeep"]
# with open("b.txt","w") as f:
#     for name in names:
#         f.write(name + "\n")
# print("Names written ot file.")


# # 10) Write a program to read only the first 10 characters from a file.
# with open("a.txt","r") as f:
    # print(f.read(10))