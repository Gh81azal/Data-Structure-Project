def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)


def multiply_matrices(m1, m2):
    size = len(m1)
    result = [[0]*size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            for k in range(size):
                result[i][k] += m1[i][j] * m2[j][k]
    return result


def recursive_calc(x, y):
    if x <= 0 or y <= 0:
        return 0
    if x > y:
        return x * y
    return recursive_calc(x, y-2) + recursive_calc(x-1, y-3) + 6


print( fibonacci(7))

M1 = [[1, 2], [3, 4]]
M2 = [[5, 6], [7, 8]]


print(multiply_matrices(M1, M2))

print( recursive_calc(3, 7))
