# Python program to change the cases of letters
# in a string
def changeTheCase(s):
    result = ""
    for i in s:
        # Changing lowercase to uppercase
        if i.islower():
            result = result + i.upper()
        # Changing uppercase to lowercase
        elif i.isupper():
            result = result + i.lower()
        else:
            result = result + i
    return result
# Driver code
inp = input("Enter String: ")
print("String after changing lowercase to uppercase and vice versa:")
print(changeTheCase(inp))
