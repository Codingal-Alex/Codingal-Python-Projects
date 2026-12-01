# Initializing matrix
x = [
    [8, 2, 3],
    [5, 1, 9],
    [3, 4, 3],
    [3.15, 4.9, 3-1],
]

# Calculate column-wise sums
for i in range(len(x[0])):
    answer = 0

    for j in range(len(x)):
        answer = answer + x[j][i]

    # Print the column sum
    print(answer, end=" ")
