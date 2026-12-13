# Input string
s = input("Enter a string: ")

# Count frequency of each character
freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

# Find first non-repeating character
for ch in s:
    if freq[ch] == 1:
        print("First non-repeating character is:", ch)
        break
else:
    print("No non-repeating character found")
