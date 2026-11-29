def solve(N):
    total = sum(int(d) for d in str(N))
    return bin(total)[2:]
