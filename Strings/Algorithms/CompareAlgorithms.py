
# CompareAlgorithms
# Comparing Rabin-Karp and KMP algorithms

def rabin_karp(text, pattern):
    n = len(text)
    m = len(pattern)

    if m > n:
        return -1

    d = 256
    q = 101

    p = 0
    t = 0
    h = 1

    for i in range(m - 1):
        h = (h * d) % q

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            t = (d * (t - ord(text[i]) * h)
                 + ord(text[i + m])) % q
            t = (t + q) % q

    return -1


def kmp(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return 0

    if m > n:
        return -1

    lps = [0] * m
    length = 0
    i = 1

    # Build LPS array
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    # Search for pattern
    i = 0
    j = 0

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            return i - j

        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1


# Main program
text = input("Enter the text: ")
pattern = input("Enter the pattern to search: ")

print("\n--- Algorithm Comparison ---")

rk_result = rabin_karp(text, pattern)
kmp_result = kmp(text, pattern)

print("\nRabin-Karp Algorithm:")
if rk_result != -1:
    print("Pattern found at index:", rk_result)
else:
    print("Pattern not found")

print("\nKMP Algorithm:")
if kmp_result != -1:
    print("Pattern found at index:", kmp_result)
else:
    print("Pattern not found")

print("\n--- Comparison ---")
print("Rabin-Karp Result:", rk_result)
print("KMP Result:", kmp_result)

if rk_result == kmp_result:
    print("Both algorithms give the same result!")
else:
    print("The algorithms give different results!")
