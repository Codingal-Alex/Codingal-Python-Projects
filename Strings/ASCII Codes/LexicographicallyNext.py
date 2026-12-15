# Program to find lexicographically next string

def nextWord(s):
    # If the string is empty
    if s == "":
        return "a"

    # Find the first character from the right which is not 'z'
    i = len(s) - 1
    while i >= 0 and s[i] == 'z':
        i -= 1

    # If all characters are 'z', append an 'a' at the end
    if i == -1:
        s = s + 'a'
    else:
        # Increment the first non-'z' character
        s = s[:i] + chr(ord(s[i]) + 1) + s[i + 1:]

    return s


inp = input("Enter string: ")
print(nextWord(inp))
