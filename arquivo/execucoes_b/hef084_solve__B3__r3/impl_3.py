def solve(N):
    # Soma os dígitos decimais de N e retorna a representação binária
    # (como string) dessa soma. Para soma 0, retorna "0".
    total = sum(int(d) for d in str(N))
    return bin(total)[2:]
