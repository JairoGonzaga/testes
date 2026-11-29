def tri(n):
    if n == 0:
        return [1]

    result = [1, 3]
    for i in range(2, n + 1):
        if i % 2 == 0:
            result.append(1 + i // 2)
        else:
            # tri(i+1) é par, então já é conhecido a partir de 1 + (i+1)/2
            next_val = 1 + (i + 1) // 2
            result.append(result[i - 1] + result[i - 2] + next_val)
    return result
