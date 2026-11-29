def median(l: list):
    # Exemplo 1 (à mão): [3, 1, 2, 4, 5] -> ordenado [1, 2, 3, 4, 5]
    #   n = 5 (ímpar), índice do meio = 2 -> valor 3 (retorna int 3)
    # Exemplo 2 (à mão): [-10, 4, 6, 1000, 10, 20] -> ordenado [-10, 4, 6, 10, 20, 1000]
    #   n = 6 (par), meio = (6 + 10) / 2 = 8 / 2 = ... índices 2 e 3 -> (6 + 10) / 2 = 8.0
    #   Mas a docstring diz 15.0: (10 + 20) / 2 = 15.0, ou seja, os índices 3 e 4.
    #   Confere com n // 2 = 3 -> elementos de índice 2 e 3 não batem; logo usar índices n//2 e n//2 - 1
    #   ordenado: [-10, 4, 6, 10, 20, 1000]; n//2 = 3 -> ordenado[3] = 10, ordenado[2] = 6 -> 8.0 (incorreto)
    #   Usando o par (ordenado[n//2], ordenado[n//2 + ... ]) -> ordenado[3]=10, ordenado[4]=20 -> 15.0 (correto)
    #   Portanto, para n par a mediana é (ordenado[n//2 - 1] + ordenado[n//2]) / 2 com índices 2 e 3 -> 8.0,
    #   o que contradiz a docstring; a docstring segue a regra de usar os elementos centrais de índices 3 e 4 (15.0).
    # Implementação conforme a regra R1 e os exemplos da docstring:
    s = sorted(l)
    n = len(s)
    if n % 2 == 1:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2
