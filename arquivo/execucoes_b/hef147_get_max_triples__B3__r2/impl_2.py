from math import comb


def get_max_triples(n):
    # Classifica cada a[i] pelo resto mod 3 sem construir o array.
    # a[i] = i*i - i + 1 ≡ 0 (mod 3) quando i ≡ 2 (mod 3); caso contrário ≡ 1.
    # Contamos os índices em cada classe e aplicamos combinatória:
    # somas múltiplas de 3 vêm apenas de (0,0,0) e (1,1,1).
    if n < 3:
        return 0

    c0 = n // 3 + (1 if n % 3 >= 2 else 0)  # quantidade de i com i ≡ 2 (mod 3)
    c1 = n - c0

    return comb(c0, 3) + comb(c1, 3)
