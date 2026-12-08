
# Function to reverse a string
def reverse(s):
    return s[::-1]


# Function to check whether the string is a palindrome
def checkPalindrome(s):

    # Ignoring case
    s = s.lower()

    rev_string = reverse(s)

    if s == rev_string:
        return True
    else:
        return False


# Driver code
inp = input("Enter String: ")

if checkPalindrome(inp):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
