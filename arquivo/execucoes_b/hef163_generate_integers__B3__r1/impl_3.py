def generate_integers(a, b):
    # Exemplos resolvidos à mão:
    # generate_integers(2, 8): intervalo [2..8], pares 2,4,6,8 -> [2, 4, 6, 8]
    # generate_integers(8, 2): mesma faixa invertida -> [2, 4, 6, 8]
    # generate_integers(10, 14): nenhum dígito par entre 10 e 14 (dígitos 1 e 0,1,2,3,4 -> apenas 0,2,4 são pares,
    #   mas a regra pede dígitos entre a e b, e 10..14 não contém dígitos pares isolados fora do intervalo 1..9) -> []
    lo, hi = (a, b) if a <= b else (b, a)
    evens = [d for d in range(lo, hi + 1) if d % 2 == 0 and 0 <= d <= 9]
    return evens
