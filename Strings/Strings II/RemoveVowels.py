
def removeVowels(s):
    result = ""

    # List containing vowels
    li = ['a', 'e', 'i', 'o', 'u']

    for i in range(len(s)):
        # Checking the presence of vowels
        if s[i].lower() in li:
            # Replacing vowels with spaces
            result = result + " "
        else:
            result = result + s[i]

    return result


# Driver code
inp = input("Enter String: ")

print("Result:", removeVowels(inp))
