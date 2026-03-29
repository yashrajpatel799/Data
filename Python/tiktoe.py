def zero_matrix(n):
    A = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        A.append(row)
    return A


def power(A, m):
    if m == 1:   # Base case: A^1 = A
        return A

    n = len(A)
    A_m = zero_matrix(n)      # Initialize result as zero matrix
    B = power(A, m - 1)       # Recursive call: compute A^(m-1)

    # Multiply A with B (i.e., A * A^(m-1))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                A_m[i][j] += A[i][k] * B[k][j]

    return A_m
n = int(input().strip())       # size of matrix
m = int(input().strip())       # power

A = []
for _ in range(n):
    row = list(map(int, input().strip().split(",")))
    A.append(row)

# Compute A^m
result = power(A, m)

# Print result in required format
for row in result:
    print(",".join(map(str, row)))