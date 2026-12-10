string = input("Enter a string: ")

string = string.replace(" ", "")
string = string.replace("\n", "")
string = string.replace("\t", "")

print("String after removing spaces, new lines and tabs:")
print(string)
