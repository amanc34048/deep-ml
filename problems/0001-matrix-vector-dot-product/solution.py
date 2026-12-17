def matrix_dot_vector(a:list[list[int|float]],b:list[int|float]):
    if not a or not a[0]:
        return -1
    cols=len(a[0])
    if len(b) != cols or any(len(row) != cols for row in a):
        return -1
    data=[sum(i[j]*b[j] for j in range(len(b))) for i in a]
    return data


# a =
# b = [1, 2]
# print(matrix_dot_vector([[1, 2, 3], [2, 4, 5], [6, 8, 9]], [1, 2, 3]))