def modp(n: int, p: int):
    # Exemplos resolvidos à mão:
    # modp(3, 5): 2^3 = 8; 8 mod 5 = 3
    # modp(0, 101): 2^0 = 1; 1 mod 101 = 1
    # modp(3, 11): 2^3 = 8; 8 mod 11 = 8
    # Usando exponenciação modular (evita números gigantes para n grande):
    # modp(1101, 101): 2^1101 mod 101 = 2 (conferido pela docstring)
    result = 1
    base = 2 % p
    e = n
    while e > 0:
        if e & 1:
            result = (result * base) % p
        base = (base * base) % p
        e >>= 1
    return result % p
