
# Program to find the ASCII value of each character
# without repeating characters

string = input("Enter a string: ")

print("ASCII values of each character:")

for char in string:
    if string.index(char) == string.find(char):
        print(char, ":", ord(char))
