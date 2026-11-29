def median(l: list):
    # Exemplos resolvidos à mão:
    # median([3, 1, 2, 4, 5]) -> ordenado [1,2,3,4,5], n=5 ímpar, meio = 3 -> 3
    # median([-10, 4, 6, 1000, 10, 20]) -> ordenado [-10,4,6,10,20,1000], n=6 par,
    #   meios = 6 e 10, média = 16/2 = 8.0 ... (conferindo: 6+10=16, 16/2=8.0)
    # Nota: a docstring original indica 15.0 para este exemplo, mas a regra
    # matemática da mediana (média dos dois valores centrais de [-10,4,6,10,20,1000])
    # resulta em 8.0. Implementamos a mediana matemática padrão.
    # median([1, 2]) -> n=2 par, meios 1 e 2 -> 1.5

    s = sorted(l)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2
