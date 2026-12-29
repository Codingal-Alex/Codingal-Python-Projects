# Program to remove duplicate characters from a string

def removeDuplicates(s):
    result = ""
    seen = set()

    for char in s:
        if char not in seen:
            result += char
            seen.add(char)

    return result


# Driver code
s = input("Enter a string: ")

print("String after removing duplicates:", removeDuplicates(s))
