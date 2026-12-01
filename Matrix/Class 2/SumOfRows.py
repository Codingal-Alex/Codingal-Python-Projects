
# Program to find the sum of each row in a matrix

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i in range(len(matrix)):
    row_sum = sum(matrix[i])
    print("Sum of row", i + 1, "=", row_sum)
