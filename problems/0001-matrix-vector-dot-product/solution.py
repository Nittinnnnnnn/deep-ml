def matrix_dot_vector(a, b):
    result = []

    for row in a:
        if len(row) != len(b):
            return -1

        score = 0
        for i in range(len(b)):
            score += row[i] * b[i]

        result.append(score)

    return result