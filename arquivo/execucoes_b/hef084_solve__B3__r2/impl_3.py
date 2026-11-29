def solve(N):
    # Exemplos resolvidos à mão:
    # N = 1000 -> soma dos dígitos = 1 -> binário "1"
    # N = 150  -> soma dos dígitos = 1+5+0 = 6 -> binário "110"
    # N = 147  -> soma dos dígitos = 1+4+7 = 12 -> binário "1100"
    total = sum(int(d) for d in str(N))
    return bin(total)[2:]
